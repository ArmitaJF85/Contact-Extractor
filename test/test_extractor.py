
import unittest

from src.extractor import extract_emails, extract_phones


class TestExtractor(unittest.TestCase):

    def test_valid_emails(self):
        text = "info@example.com and ali@gmail.com"

        self.assertEqual(
            extract_emails(text),
            ["info@example.com", "ali@gmail.com"]
        )

    def test_invalid_emails(self):
        text = "ali@@test user@.com"

        self.assertEqual(extract_emails(text), [])

    def test_valid_phones(self):
        text = """
        09123456789
        +989351234567
        021-12345678
        (021) 12345678
        """

        self.assertEqual(
            extract_phones(text),
            [
                "09123456789",
                "+989351234567",
                "021-12345678",
                "(021) 12345678"
            ]
        )

    def test_ignore_year_and_time(self):
        text = "Founded in 2015. Time: 8:00 to 16:00."

        self.assertEqual(extract_phones(text), [])

    def test_invalid_short_phone(self):
        text = "0912345"

        self.assertEqual(extract_phones(text), [])


if __name__ == "__main__":
    unittest.main()
