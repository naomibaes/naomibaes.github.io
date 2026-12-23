#!/usr/bin/env python3
"""Generate the presentation inventory from canonical Hugo records; check hosted PDFs.

Run without arguments to refresh docs/presentations/inventory.csv.
Run --check in CI to validate records and require a current inventory (no writes).
"""
import argparse
import csv
import hashlib
import io
import re
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ['id', 'title', 'event', 'date', 'type', 'presenters', 'website_page',
          'slideshare_url', 'metadata_status', 'pdf_availability', 'local_pdf',
          'poster_availability', 'size_mib', 'migration_status', 'missing_information']


def read_record(path):
    parts = re.split(r'^---\s*$', path.read_text(encoding='utf-8-sig'), maxsplit=2, flags=re.M)
    return yaml.safe_load(parts[1])


def inventory(root):
    rows, errors, hashes, identities = [], [], {}, set()
    for path in sorted((root / 'content/talks').glob('*/index.md'), key=lambda p: p.parent.name.casefold()):
        d = read_record(path)
        source = d.get('presentation_source') or {}
        slug = path.parent.name
        pdf = path.parent / 'slides.pdf'
        poster = path.parent / 'poster.pdf'
        key = (d['title'].casefold(), str(d.get('date', ''))[:10], d.get('event'))
        if key in identities:
            errors.append('Duplicate event: ' + slug)
        identities.add(key)
        if not d.get('presenters'):
            errors.append('Missing presenter: ' + slug)
        for field in ('related_publications', 'related_resources'):
            for ref in d.get(field) or []:
                if not (root / 'content' / ref / 'index.md').is_file():
                    errors.append('Missing related record: ' + ref)
        for asset in (pdf, poster):
            if not asset.exists():
                continue
            data = asset.read_bytes()
            if not data.startswith(b'%PDF-'):
                errors.append('Invalid PDF signature: ' + str(asset))
            digest = hashlib.sha256(data).hexdigest()
            if digest in hashes:
                errors.append('Duplicate PDF: ' + str(asset) + ' and ' + hashes[digest])
            hashes[digest] = str(asset.relative_to(root))
            evidence = source.get('pdf' if asset == pdf else 'poster') or {}
            if digest != evidence.get('sha256'):
                errors.append('Missing or mismatched provenance hash: ' + str(asset.relative_to(root)))
            if source.get('public_status') != 'verified-public' and not source.get('publication_approval'):
                errors.append('Publication permission/public availability missing: ' + slug)
        if pdf.exists() and d.get('url_slides') != 'slides.pdf':
            errors.append('Talk does not use canonical local slides: ' + slug)
        if d.get('url_slides') == 'slides.pdf' and not pdf.is_file():
            errors.append('Missing canonical slides: ' + slug)
        notes = source.get('notes') or []
        has_poster_record = bool(d.get('url_poster')) or 'poster' in d.get('presentation_type', '').lower()
        rows.append(dict(zip(FIELDS, [
            slug, d['title'], d.get('event', ''), str(d.get('date', ''))[:10],
            d.get('presentation_type', ''), '; '.join(d.get('presenters') or []),
            '/talks/' + slug.lower() + '/', source.get('slideshare_url', ''),
            source.get('metadata_status') or ('Individual SlideShare page retrieved; title/transcript checked' if source.get('slideshare_url') else 'Website record; no matching SlideShare upload'),
            'Hosted' if pdf.exists() else ('Not applicable: poster record' if not source.get('slideshare_url') else 'Export needed'),
            pdf.relative_to(root).as_posix() if pdf.exists() else '',
            'Hosted' if poster.exists() else ('Export needed; external evidence retained' if has_poster_record else ''),
            round(pdf.stat().st_size / 1048576, 2) if pdf.exists() else '',
            'Local PDF primary' if pdf.exists() else 'Awaiting export',
            ' | '.join(notes),
        ])))
    # Coauthor-prepared materials can live on a paper page without a personal talk record.
    for path in sorted((root / 'content/publication').glob('*/index.md'), key=lambda p: p.parent.name.casefold()):
        d = read_record(path)
        materials = d.get('presentation_materials') or {}
        pdf = path.parent / 'slides.pdf'
        presentations = d.get('coauthor_presentations') or []
        for item in presentations:
            poster = item['group'] == 'posters'
            rows.append(dict(
                id=path.parent.name + '_' + item['group'], title=d['title'],
                event=d.get('publication_short', ''), date=item.get('date') or item['month'],
                type='Coauthored poster' if poster else 'Coauthored conference presentation',
                presenters='; '.join(item['presenters']),
                website_page='/publication/' + path.parent.name.lower() + '/',
                metadata_status=('Date confirmed by Naomi. ' if item.get('date') else 'Month only. ') + item['source'],
                pdf_availability='Hosted on paper page' if not poster and pdf.exists() else '',
                local_pdf=pdf.relative_to(root).as_posix() if not poster and pdf.exists() else '',
                size_mib=round(pdf.stat().st_size/1048576, 2) if not poster and pdf.exists() else '',
                poster_availability='Hosted (PNG)' if poster and (path.parent / 'poster.png').exists() else '',
                migration_status='Coauthored work presented by colleagues',
                missing_information='' if item.get('date') else 'Exact date not recorded.'))
        if not materials or not pdf.exists():
            continue
        data = pdf.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        provenance = materials.get('slides') or {}
        if not data.startswith(b'%PDF-') or digest != provenance.get('sha256'):
            errors.append('Invalid publication slides or provenance: ' + path.parent.name)
        if not provenance.get('publication_approval'):
            errors.append('Publication slides approval missing: ' + path.parent.name)
        if digest in hashes:
            errors.append('Duplicate PDF: ' + str(pdf))
        hashes[digest] = str(pdf.relative_to(root))
        if presentations:
            continue
        rows.append(dict(id=path.parent.name + '_materials', title=d['title'],
                         event=d.get('publication_short', ''), date=materials.get('event_date', ''),
                         type='Coauthored conference presentation materials',
                         presenters='; '.join(materials.get('presenters') or []),
                         website_page='/publication/' + path.parent.name.lower() + '/',
                         metadata_status='Supplied PDF checked; event date not recorded' if materials.get('presenters') else 'Supplied PDF checked; event date/presenter not recorded',
                         pdf_availability='Hosted on paper page', local_pdf=pdf.relative_to(root).as_posix(),
                         poster_availability='Hosted (PNG)' if (path.parent / 'poster.png').exists() else '',
                         size_mib=round(pdf.stat().st_size/1048576, 2), migration_status='Local PDF primary',
                         missing_information='Preparation: ' + ', '.join(materials.get('prepared_by') or []) +
                         ('. Not attributed as a personal talk. Presentation date unverified.' if materials.get('presenters') else '. Not attributed as a personal talk. Presentation date and presenter unverified.')))
    pending = root / 'docs/presentations/pending.yaml'
    for d in yaml.safe_load(pending.read_text(encoding='utf-8')) or []:
        rows.append(dict(id=d['id'], title=d['title'], event=d['event'], date=d['date'],
                         type=d['presentation_type'], slideshare_url=d['slideshare_url'],
                         metadata_status=d['metadata_status'], pdf_availability=d['pdf_status'],
                         migration_status='Awaiting factual clarification', missing_information=d['notes']))
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue(), errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    rendered, errors = inventory(ROOT)
    target = ROOT / 'docs/presentations/inventory.csv'
    if args.check:
        if not target.exists() or target.read_text(encoding='utf-8') != rendered:
            errors.append('Inventory is stale: run python scripts/presentation_inventory.py')
    else:
        target.write_text(rendered, encoding='utf-8')
    if errors:
        raise SystemExit('\n'.join(errors))
    print('Presentation inventory and canonical PDF checks passed.')


if __name__ == '__main__':
    main()
