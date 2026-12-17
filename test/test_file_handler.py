import tempfile
import unittest
from pathlib import Path
from src.file_handler import read_file, write_file

class TestFileHandler(unittest.TestCase):
    def test_read_utf8_file(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"sample.txt"; p.write_text("Hello جهان",encoding="utf-8")
            self.assertEqual(read_file(p),"Hello جهان")
    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertIsNone(read_file(Path(d)/"missing.txt"))
    def test_empty_file(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"empty.txt"; p.write_text("",encoding="utf-8")
            self.assertEqual(read_file(p),"")
    def test_write_file_creates_parent(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"nested"/"result.txt"
            self.assertTrue(write_file(p,"remaining text"))
            self.assertEqual(p.read_text(encoding="utf-8"),"remaining text")
    def test_write_rejects_non_string(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertFalse(write_file(Path(d)/"result.txt",None))

if __name__ == "__main__": unittest.main()
