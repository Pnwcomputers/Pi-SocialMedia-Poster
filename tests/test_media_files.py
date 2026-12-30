"""Which files can be attached to a post. Needs no server, network or account."""
import os
import tempfile
import unittest
from pathlib import Path

from app.media import media_file


class MediaFiles(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.folder = self.base / "uploads"
        (self.folder / "2026").mkdir(parents=True)
        (self.base / "uploads-old").mkdir()
        for file in ("uploads/a.png", "uploads/2026/b.png", "uploads-old/c.png", "settings.txt"):
            (self.base / file).write_text("x")

    def test_files_in_the_folder_are_found(self):
        for name in ("a.png", "2026/b.png", str(self.folder / "a.png")):
            self.assertTrue(media_file(name, str(self.folder)).is_file())

    def test_anything_else_is_refused(self):
        os.symlink(self.base / "settings.txt", self.folder / "link.png")
        for name in ("../settings.txt", str(self.base / "settings.txt"), "../uploads-old/c.png",
                     "link.png", "missing.png", "2026", ""):
            with self.subTest(name=name), self.assertRaises(ValueError):
                media_file(name, str(self.folder))


if __name__ == "__main__":
    unittest.main()
