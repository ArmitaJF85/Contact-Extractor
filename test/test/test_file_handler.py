import unittest
import os
from src.file_handler import read_file


class TestFileHandler(unittest.TestCase):

    def test_read_file_success(self):
        file_name = "test_sample.txt"

        with open(file_name, "w", encoding="utf-8") as file:
            file.write("Hello World")

        result = read_file(file_name)

        self.assertEqual(result, "Hello World")

        os.remove(file_name)

    def test_file_not_found(self):
        result = read_file("missing_file.txt")

        self.assertIsNone(result)


if __name__ == "main":
    unittest.main()