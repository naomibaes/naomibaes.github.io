"""Write one actionable GitHub job summary; never create issues or comments."""
import json
import os
from pathlib import Path

reports = Path('.maintenance-reports')
path = reports / 'external.json'
if not path.exists():
    path = reports / 'validation.json'
lines = ['# Website health audit', '', 'Review findings below; fix confirmed defects on a branch and open a draft PR. No deployment is performed.', '']
if not path.exists():
    lines += ['Build or validation did not produce a report. Inspect failed workflow steps and repair the build first.']
else:
    data = json.loads(path.read_text(encoding='utf-8'))
    lines += [f"Publications: {len(data['publications'])}; duplicate groups: {len(data['duplicates'])}; current source/internal findings: {len(data['issues'])}.", '']
    for issue in data['issues']:
        lines.append('- Verify/fix: `' + issue.replace('`', '') + '`')
    for duplicate in data['duplicates']:
        lines.append('- Reconcile duplicate publication records: ' + ', '.join(duplicate['paths']))
    for result in data['external']:
        if result['outcome'] != 'reachable':
            action = 'Repair confirmed broken URL' if result['outcome'] == 'broken' else 'Check manually; host may block bots'
            lines.append(f"- {action}: {result['url']} (sources: {', '.join(result['sources'])})")
    lines += ['', 'Download the website-validation artifact for exact statuses, redirects, and resolved baseline findings.']
text = '\n'.join(lines) + '\n'
reports.mkdir(exist_ok=True)
(reports / 'health.md').write_text(text, encoding='utf-8')
if os.environ.get('GITHUB_STEP_SUMMARY'):
    with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8') as stream:
        stream.write(text)
print(text)
