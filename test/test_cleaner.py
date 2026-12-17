import unittest
from src.cleaner import remove_contacts

class TestCleaner(unittest.TestCase):
    def test_remove_contacts_and_preserve_other_text(self):
        text = "Email: info@example.com\nPhone: 09123456789\nFounded in 2015.\nTime: 8:00."
        result = remove_contacts(text)
        self.assertNotIn("info@example.com", result)
        self.assertNotIn("09123456789", result)
        self.assertIn("Founded in 2015.", result)
        self.assertIn("Time: 8:00.", result)
    def test_normal_text_is_unchanged(self):
        text = "Hello!\nThis is ordinary text."
        self.assertEqual(remove_contacts(text), text)
    def test_invalid_examples_are_preserved(self):
        text = "ali@@test user@.com 0912345"
        self.assertEqual(remove_contacts(text), text)
    def test_empty_text(self): self.assertEqual(remove_contacts(""), "")

if __name__ == "__main__": unittest.main()
