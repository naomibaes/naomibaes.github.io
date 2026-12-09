"""Regression checks for the maintenance gates, using temporary source/build fixtures."""
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

SPEC = importlib.util.spec_from_file_location('validate_site', Path(__file__).parents[1] / 'validate_site.py')
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class ValidationTests(unittest.TestCase):
    def test_duplicates_match_normalized_title_and_doi_url(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for slug, title, doi in [('one', 'A Study: Meaning!', 'https://doi.org/10.1234/ABC'), ('two', 'A study meaning', '10.1234/abc')]:
                path = root / 'content/publication' / slug / 'index.md'
                path.parent.mkdir(parents=True)
                path.write_text(f'---\ntitle: "{title}"\ndoi: {doi}\nauthors: [admin]\ndate: 2026-01-01\npublication: Venue\npublication_types: [paper-conference]\nabstract: Verified abstract\n---\n', encoding='utf-8')
            issues, duplicates, records = validator.source_issues(root)
            self.assertFalse(issues)
            self.assertEqual(len(records), 2)
            self.assertEqual({d['kind'] for d in duplicates}, {'doi', 'title'})

    def test_bad_front_matter_and_missing_publication_fields_are_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            path = root / 'content/publication/one/index.md'
            path.parent.mkdir(parents=True)
            path.write_text('---\ntitle: Only title\n---\n', encoding='utf-8')
            bad = root / 'content/broken.md'
            bad.write_text('No metadata', encoding='utf-8')
            issues, _, _ = validator.source_issues(root)
            self.assertTrue(any('missing authors' in issue for issue in issues))
            self.assertTrue(any('missing YAML front matter' in issue for issue in issues))

    def test_links_resolve_relative_absolute_fragments_and_case(self):
        with tempfile.TemporaryDirectory() as temp:
            site = Path(temp)
            (site / 'target').mkdir()
            (site / 'target/index.html').write_text('<h1 id="valid">Title</h1>', encoding='utf-8')
            (site / 'index.html').write_text('''<a href="target/#valid">relative</a>
<a href="https://naomibaes.github.io/target/#valid">absolute</a>
<a href="/target/#absent">bad fragment</a><a href="/Target/">bad case</a>
<img src="/missing.png"><a href="https://publisher.example/paper">external</a>''', encoding='utf-8')
            issues, external = validator.rendered_issues(site)
            self.assertEqual(len(issues), 3)
            self.assertTrue(any('missing fragment /target/#absent' in issue for issue in issues))
            self.assertIn('https://publisher.example/paper', external)

    def test_external_blocking_is_not_called_broken(self):
        for status, outcome in [(404, 'broken'), (410, 'broken'), (403, 'needs_manual_check'), (429, 'needs_manual_check'), (500, 'needs_manual_check')]:
            with self.subTest(status=status), patch.object(validator, 'urlopen', side_effect=HTTPError('https://example.org/', status, 'test', {}, None)):
                self.assertEqual(validator.check_external(('https://example.org/', {'/index.html'}))['outcome'], outcome)

    def test_missing_source_and_image_srcset(self):
        with tempfile.TemporaryDirectory() as temp:
            site = Path(temp)
            (site / 'index.html').write_text('<source srcset="/absent.webp 1x, /absent2.webp 2x">', encoding='utf-8')
            issues, _ = validator.rendered_issues(site)
            self.assertEqual(len(issues), 2)


if __name__ == '__main__':
    unittest.main()
