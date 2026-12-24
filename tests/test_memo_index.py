"""Checks which PDFs may be in the memos folder."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_memo_index


class Validation(unittest.TestCase):
    def check(self, *pdfs):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "memos").mkdir()
            for name in pdfs:
                (root / "memos" / name).write_bytes(b"%PDF-")
            with mock.patch.object(build_memo_index, "ROOT", root):
                build_memo_index.validate([
                    {"number": 3, "status": "active", "file": "memos/memo-003-r2.pdf"},
                    {"number": 37, "status": "announced"}])

    def test_an_earlier_revision_may_stay(self):
        self.check("memo-003-r2.pdf", "memo-003-r1.pdf", "LightWorkMemo003-r1.pdf")

    def test_a_memo_that_is_not_in_the_catalog_is_reported(self):
        for name in ("memo-030-r1.pdf", "memo-037-r1.pdf", "notes.pdf"):
            with self.assertRaisesRegex(ValueError, name):
                self.check("memo-003-r2.pdf", name)

    def test_a_missing_pdf_is_reported(self):
        with self.assertRaisesRegex(ValueError, "Missing current memo"):
            self.check("memo-003-r1.pdf")


if __name__ == "__main__":
    unittest.main()
