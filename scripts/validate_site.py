#!/usr/bin/env python3
"""Validate source metadata and an isolated Hugo build. No content is modified."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timezone
from html.parser import HTMLParser
import json
from pathlib import Path
import posixpath
import re
import sys
import unicodedata
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urljoin, urlsplit
from urllib.request import Request, urlopen
import yaml

ROOT = Path(__file__).resolve().parents[1]
HOST = 'naomibaes.github.io'


def normalized(value):
    return re.sub(r'[^\w]+', '', unicodedata.normalize('NFKC', str(value)).casefold())


def doi_key(value):
    return re.sub(r'^(https?://(dx\.)?doi.org/|doi:\s*)', '', str(value).strip(), flags=re.I).lower()


class Document(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.links = []
        self.base = None
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get('id'):
            self.ids.add(attrs['id'])
        if tag == 'a' and attrs.get('name'):
            self.ids.add(attrs['name'])
        if tag == 'base':
            self.base = attrs.get('href')
        for field in ('href', 'src', 'poster'):
            if attrs.get(field) and tag != 'base':
                self.links.append(attrs[field])
        if attrs.get('srcset'):
            self.links.extend(part.strip().split()[0] for part in attrs['srcset'].split(',') if part.strip())


def source_issues(root):
    issues, duplicates = set(), []
    titles, dois = defaultdict(list), defaultdict(list)
    records = []
    for path in sorted((root / 'content').rglob('*.md')):
        rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding='utf-8-sig')
        parts = re.split(r'^---\s*$', text, maxsplit=2, flags=re.M)
        if len(parts) != 3 or parts[0].strip():
            issues.add(f'metadata|{rel}|missing YAML front matter')
            continue
        try:
            data = yaml.safe_load(parts[1]) or {}
            if not isinstance(data, dict):
                raise ValueError('front matter must be a mapping')
        except (yaml.YAMLError, ValueError) as error:
            issues.add(f'metadata|{rel}|invalid YAML: {error}')
            continue
        if path.parent.parent.name != 'publication' or path.name != 'index.md':
            continue
        if data.get('layout') == 'legacy-redirect':
            continue
        records.append({'path': rel, 'title': data.get('title'), 'doi': data.get('doi')})
        for field in ('title', 'authors', 'date', 'publication', 'publication_types', 'abstract'):
            if not data.get(field):
                issues.add(f'metadata|{rel}|missing {field}')
        for field in ('authors', 'publication_types'):
            if data.get(field) and not isinstance(data[field], list):
                issues.add(f'metadata|{rel}|{field} must be a list')
        if data.get('date'):
            try:
                date.fromisoformat(str(data['date'])[:10])
            except ValueError:
                issues.add(f'metadata|{rel}|invalid date')
        if data.get('title'):
            titles[normalized(data['title'])].append(rel)
        if data.get('doi'):
            key = doi_key(data['doi'])
            dois[key].append(rel)
            if not re.fullmatch(r'10\.\d{4,9}/\S+', key):
                issues.add(f'metadata|{rel}|invalid DOI')
        else:
            issues.add(f'metadata|{rel}|DOI needs verification (may be unavailable)')
        if data.get('slides') == 'example' or 'internal-project' in (data.get('projects') or []):
            issues.add(f'metadata|{rel}|template example association')
        for link in data.get('links') or []:
            if isinstance(link, dict) and link.get('url') and not link.get('name'):
                issues.add(f'metadata|{rel}|unnamed custom link')
    for kind, groups in [('title', titles), ('doi', dois)]:
        for key, paths in groups.items():
            if len(paths) > 1:
                duplicates.append({'kind': kind, 'key': key, 'paths': paths})
    return issues, duplicates, records


def rendered_issues(site):
    files = {p.relative_to(site).as_posix(): p for p in site.rglob('*') if p.is_file()}
    documents = {name: Document(path.read_text(encoding='utf-8')) for name, path in files.items() if name.endswith('.html')}
    issues, external = set(), defaultdict(set)
    for name, doc in documents.items():
        route = '/' + (name[:-10] if name.endswith('index.html') else name)
        page_url = 'https://' + HOST + route
        for link in doc.links:
            url = urlsplit(urljoin(doc.base or page_url, link))
            if url.scheme not in ('http', 'https'):
                continue
            if url.netloc != HOST:
                external[url._replace(fragment='').geturl()].add('/' + name)
                continue
            target = posixpath.normpath(unquote(url.path)).lstrip('/')
            if target == '.':
                target = ''
            candidates = [target, target.rstrip('/') + '/index.html' if target else 'index.html']
            found = next((p for p in candidates if p in files), None)
            # Search assets are generated by Pagefind after Hugo, checked separately in CI.
            if target.startswith('pagefind/'):
                continue
            if found is None:
                issues.add(f'link|/{name}|missing {url.path}')
            elif url.fragment and found in documents and unquote(url.fragment) not in documents[found].ids:
                issues.add(f'link|/{name}|missing fragment {url.path}#{url.fragment}')
    return issues, external


def check_external(item):
    url, sources = item
    result = {'url': url, 'sources': sorted(sources)}
    try:
        request = Request(url, headers={'User-Agent': 'AcademicWebsiteMaintenance/1.0 (link audit)'})
        with urlopen(request, timeout=12) as response:
            result.update(status=response.status, final_url=response.url, outcome='reachable')
    except HTTPError as error:
        result.update(status=error.code, outcome='broken' if error.code in (404, 410) else 'needs_manual_check')
    except (URLError, TimeoutError, OSError, ValueError) as error:
        result.update(outcome='needs_manual_check', error=str(error))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--site', type=Path, default=ROOT / '.maintenance-build')
    parser.add_argument('--baseline', type=Path, default=ROOT / 'scripts/validation-baseline.json')
    parser.add_argument('--report', type=Path, default=ROOT / '.maintenance-reports/validation.json')
    parser.add_argument('--write-baseline', action='store_true', help='Explicitly snapshot known debt; review diff, never use to hide regressions')
    parser.add_argument('--external', action='store_true', help='Network audit; only 404/410 are classified as broken')
    args = parser.parse_args()
    if not (args.site / 'index.html').is_file():
        parser.error('Build the site into --site first; index.html was not found')
    issues, duplicates, records = source_issues(ROOT)
    links, external = rendered_issues(args.site)
    issues |= links
    if args.write_baseline:
        args.baseline.write_text(json.dumps({'reason': 'Existing debt audited 2026-12-09; remove entries as fixed; additions require review.', 'issues': sorted(issues)}, indent=2) + '\n', encoding='utf-8')
    known = set(json.loads(args.baseline.read_text(encoding='utf-8-sig'))['issues']) if args.baseline.exists() else set()
    new = sorted(issues - known)
    results = []
    if args.external:
        with ThreadPoolExecutor(max_workers=8) as pool:
            results = list(pool.map(check_external, sorted(external.items())))
    report = {'checked_at': datetime.now(timezone.utc).isoformat(), 'publications': records, 'duplicates': duplicates,
              'issues': sorted(issues), 'new_issues': new, 'resolved_baseline_entries': sorted(known - issues),
              'external': results, 'external_url_count': len(external)}
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(f'{len(records)} publications; {len(duplicates)} duplicate groups; {len(issues)} existing/current issues; {len(new)} new issues.')
    for issue in new:
        print(issue)
    print(f'Report: {args.report}')
    if results:
        print(f"External: {sum(r['outcome'] == 'broken' for r in results)} HTTP 404/410; {sum(r['outcome'] == 'needs_manual_check' for r in results)} need manual checks.")
    return int(bool(new or duplicates or any(r['outcome'] == 'broken' for r in results)))


if __name__ == '__main__':
    sys.exit(main())
