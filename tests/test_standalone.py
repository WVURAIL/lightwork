import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_site import Links, check_navigation
from standalone import blob_id, restore


class OriginalFilesTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.site = self.root / "_site"
        self.site.mkdir()
        self.docs = self.root / "docs"
        self.docs.mkdir()

        def git(*args):
            return subprocess.check_output(
                ["git", "-c", "user.name=Test", "-c", "user.email=test@example.org", *args],
                cwd=self.root).decode().strip()

        git("init", "-q")
        originals = {"copy.pdf": b"first", "old.pdf": b"other"}
        for name, data in originals.items():
            (self.root / name).write_bytes(data)
        git("add", ".")
        git("commit", "-qm", "Original files")
        self.index = {"revision": git("rev-parse", "HEAD"),
                      "files": {k: blob_id(v) for k, v in originals.items()}}
        self.save_index()
        (self.docs / "file-map.json").write_text(json.dumps({
            "files": {"old.pdf": "current.pdf"}, "published_files": ["old.pdf"]}))
        (self.docs / "original-index.html").write_text('<a href="old.pdf">Original</a>')
        (self.root / "current.pdf").write_bytes(b"new")
        for name in ("current.pdf", "old.pdf"):
            (self.site / name).write_bytes(b"new")

    def save_index(self):
        (self.docs / "standalone-files.json").write_text(json.dumps(self.index))

    def test_restore_distinct_originals_without_changing_current_file(self):
        restore(self.site, self.root)
        restore(self.site, self.root)
        self.assertEqual((self.site / "copy.pdf").read_bytes(), b"first")
        self.assertEqual((self.site / "old.pdf").read_bytes(), b"other")
        self.assertEqual((self.site / "current.pdf").read_bytes(), b"new")

    def test_wrong_hash_at_valid_path(self):
        self.index["files"]["old.pdf"] = blob_id(b"first")
        self.save_index()
        with self.assertRaisesRegex(ValueError, "pinned tree"):
            restore(self.site, self.root)
        self.assertFalse((self.site / "copy.pdf").exists())

    def test_refuse_collision(self):
        (self.site / "old.pdf").write_bytes(b"unrelated")
        with self.assertRaisesRegex(ValueError, "unrelated content"):
            restore(self.site, self.root)

    def test_broken_original_link(self):
        (self.docs / "original-index.html").write_text('<a href="missing.pdf">Missing</a>')
        with self.assertRaisesRegex(ValueError, "index target"):
            restore(self.site, self.root)


class NavigationTest(unittest.TestCase):
    def test_old_targets_and_both_dspira_destinations(self):
        parsed = Links()
        parsed.feed('<a href="https://rail.wvu.edu/dspira/">Home</a>'
                    '<a href="https://rail.wvu.edu/dspira/start/">Start</a>'
                    '<h1 id="lightwork-memo-series"></h1><h2 id="lightwork-videos-series"></h2>'
                    '<h3 id="elevation-axis-template--"></h3><h3 id="elevation-mount-template--"></h3>')
        check_navigation(parsed)
        parsed.links.append("/dspira/start/")
        with self.assertRaisesRegex(ValueError, "DSPIRA"):
            check_navigation(parsed)
        parsed.links.pop()
        parsed.ids.pop()
        with self.assertRaisesRegex(ValueError, "bookmark"):
            check_navigation(parsed)
