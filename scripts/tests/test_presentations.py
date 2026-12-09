"""Protect provenance, canonical PDF storage and event identity gates."""
import hashlib
import csv
import io
import importlib.util
from pathlib import Path
import tempfile
import unittest
import yaml

SPEC = importlib.util.spec_from_file_location('presentation_inventory', Path(__file__).parents[1] / 'presentation_inventory.py')
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class PresentationTests(unittest.TestCase):
    def make_record(self, root, slug='one', public=True, digest=None):
        path = root / 'content/talks' / slug
        path.mkdir(parents=True)
        pdf = b'%PDF-1.7\nfixture'
        (path/'slides.pdf').write_bytes(pdf)
        data = dict(title='Research talk', event='Seminar', date='2026-01-01',
                    presenters=['Presenter'], url_slides='slides.pdf',
                    presentation_source=dict(pdf=dict(sha256=digest or hashlib.sha256(pdf).hexdigest())))
        if public:
            data['presentation_source']['public_status'] = 'verified-public'
        (path/'index.md').write_text('---\n'+yaml.safe_dump(data)+'---\n', encoding='utf-8')

    def pending(self, root):
        path = root/'docs/presentations'
        path.mkdir(parents=True)
        (path/'pending.yaml').write_text('[]', encoding='utf-8')

    def test_publication_materials_do_not_infer_presenter_or_event_date(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.pending(root)
            path = root/'content/publication/aacl'
            path.mkdir(parents=True)
            data = b'%PDF-1.7\nfixture'
            (path/'slides.pdf').write_bytes(data)
            record = dict(title='Paper', date='2026-10-02', publication_short='AACL 2026',
                          presentation_materials=dict(prepared_by=['Jemima Kang', 'Alsa Wu'],
                          slides=dict(sha256=hashlib.sha256(data).hexdigest(), publication_approval='Explicit owner approval')))
            (path/'index.md').write_text('---\n'+yaml.safe_dump(record)+'---\n', encoding='utf-8')
            rendered, errors = validator.inventory(root)
            self.assertFalse(errors)
            row = list(csv.DictReader(io.StringIO(rendered)))[0]
            self.assertEqual(row['presenters'], '')
            self.assertEqual(row['date'], '')
            self.assertIn('Jemima Kang', row['missing_information'])
            self.assertEqual(row['website_page'], '/publication/aacl/')

    def test_inventory_order_is_identical_on_windows_and_linux(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.pending(root)
            self.make_record(root, slug='Zebra')
            self.make_record(root, slug='apple')
            rendered, _ = validator.inventory(root)
            rows = list(csv.DictReader(io.StringIO(rendered)))
            self.assertEqual([row['id'] for row in rows], ['apple', 'Zebra'])

    def test_unapproved_pdf_cannot_pass_even_when_draft(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.pending(root)
            self.make_record(root, public=False)
            path = root/'content/talks/one/index.md'
            path.write_text(path.read_text().replace('title:', 'draft: true\ntitle:'), encoding='utf-8')
            _, errors = validator.inventory(root)
            self.assertTrue(any('permission/public availability missing' in e for e in errors))

    def test_tampered_pdf_hash_fails(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.pending(root)
            self.make_record(root, digest='incorrect')
            _, errors = validator.inventory(root)
            self.assertTrue(any('mismatched provenance hash' in e for e in errors))

    def test_duplicate_pdf_and_duplicate_event_fail(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.pending(root)
            self.make_record(root)
            self.make_record(root, slug='two')
            _, errors = validator.inventory(root)
            self.assertTrue(any('Duplicate PDF' in e for e in errors))
            self.assertTrue(any('Duplicate event' in e for e in errors))


if __name__ == '__main__':
    unittest.main()
