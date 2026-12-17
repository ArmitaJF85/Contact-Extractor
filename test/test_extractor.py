import unittest
from src.extractor import extract_emails, extract_phones

class TestExtractor(unittest.TestCase):
    def test_valid_emails(self):
        self.assertEqual(extract_emails("info@example.com and ali.rezaei@company.co.ir"), ["info@example.com", "ali.rezaei@company.co.ir"])
    def test_invalid_emails(self):
        self.assertEqual(extract_emails("ali@@test user@.com user@example user..name@example.com"), [])
    def test_valid_phone_formats(self):
        text = "09123456789 +989351234567 021-12345678 (021) 77654321"
        self.assertEqual(extract_phones(text), ["09123456789", "+989351234567", "021-12345678", "(021) 77654321"])
    def test_years_and_times_are_not_phones(self):
        self.assertEqual(extract_phones("Founded in 2015. Time: 8:00 to 16:00."), [])
    def test_short_phone_is_rejected(self):
        self.assertEqual(extract_phones("0912345"), [])
    def test_phone_inside_longer_digits_is_rejected(self):
        self.assertEqual(extract_phones("123091234567890"), [])
    def test_empty_text(self):
        self.assertEqual(extract_emails(""), [])
        self.assertEqual(extract_phones(""), [])
    def test_non_string_input(self):
        with self.assertRaises(TypeError): extract_emails(None)

if __name__ == "__main__": unittest.main()
