#!/usr/bin/env python3
"""Read-only scan of the permanent PDF intake; originals are never changed.

Use --folder or PRESENTATION_INTAKE to override the default outside Git.
Title text is included when the optional pypdf package is available.
No filename or title match constitutes publication permission.
"""
import argparse
import hashlib
import json
import os
import subprocess
from pathlib import Path
from presentation_inventory import ROOT, read_record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    configured = os.environ.get('PRESENTATION_INTAKE')
    if not configured:
        result = subprocess.run(['git', 'config', '--local', '--get', 'presentations.intake'],
                                cwd=ROOT, capture_output=True, text=True)
        configured = result.stdout.strip() if result.returncode == 0 else None
    parser.add_argument('--folder', type=Path, default=Path(configured) if configured else None)
    args = parser.parse_args()
    if args.folder is None:
        raise SystemExit('Set PRESENTATION_INTAKE, local Git presentations.intake, or --folder.')
    if not args.folder.is_dir():
        raise SystemExit('Intake folder not found: ' + str(args.folder))
    known = {}
    for path in (ROOT / 'content/talks').glob('*/index.md'):
        source = read_record(path).get('presentation_source') or {}
        for kind in ['pdf', 'poster']:
            if source.get(kind):
                known[source[kind]['sha256']] = str(path.parent.relative_to(ROOT))
    try:
        from pypdf import PdfReader
    except ImportError:
        PdfReader = None
    seen = {}
    rows = []
    for path in sorted(args.folder.glob('*.pdf')):
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        row = dict(filename=path.name, sha256=digest, size_mib=round(path.stat().st_size/1048576, 2),
                   canonical_match=known.get(digest), duplicate_of=seen.get(digest),
                   review_compression=path.stat().st_size > 10 * 1048576)
        seen.setdefault(digest, path.name)
        if PdfReader:
            try:
                pdf = PdfReader(path)
                row.update(pages=len(pdf.pages), title_slide=pdf.pages[0].extract_text())
            except Exception as error:
                row['inspection_error'] = str(error)
        rows.append(row)
    print(json.dumps(rows, ensure_ascii=True, indent=2))


if __name__ == '__main__':
    main()
