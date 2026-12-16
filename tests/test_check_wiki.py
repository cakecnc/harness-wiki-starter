import json
from pathlib import Path
import tempfile
import unittest

from scripts.check_wiki import check, fingerprint


class CheckWikiTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "raw").mkdir()
        (self.root / "wiki").mkdir()
        self.source = self.root / "raw" / "one.md"
        self.source.write_bytes(b"Wednesday\n")
        self.manifest = self.root / "wiki" / "sources.json"
        self.manifest.write_text(json.dumps({"one.md": fingerprint(b"Wednesday\n")}), encoding="utf-8")

    def test_baseline_and_windows_line_endings(self):
        self.assertEqual(check(self.root)[0], 0)
        self.source.write_bytes(b"Wednesday\r\n")
        self.assertEqual(check(self.root)[0], 0)

    def test_changed_source_is_stale(self):
        self.source.write_bytes(b"Friday\n")
        self.assertEqual(check(self.root)[0], 1)

    def test_missing_source(self):
        self.source.unlink()
        self.assertEqual(check(self.root)[0], 2)

    def test_parent_path_is_rejected(self):
        self.manifest.write_text(json.dumps({"../one.md": fingerprint(b"Wednesday\n")}), encoding="utf-8")
        self.assertEqual(check(self.root)[0], 2)

    def test_symlink_is_rejected(self):
        self.source.unlink()
        try:
            self.source.symlink_to(self.manifest)
        except OSError:
            self.skipTest("symlinks are unavailable in this environment")
        self.assertEqual(check(self.root)[0], 2)

    def test_duplicate_keys_are_rejected(self):
        self.manifest.write_text('{"one.md":1,"one.md":2}', encoding="utf-8")
        self.assertEqual(check(self.root)[0], 2)
