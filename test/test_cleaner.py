
import unittest

from src.cleaner import remove_contacts


class TestCleaner(unittest.TestCase):

    def test_remove_emails_and_phones(self):

        text = (
            "Email: info@example.com\n"
            "Phone: 09123456789\n"
            "Founded in 2015.\n"
            "Time: 8:00."
        )

        result = remove_contacts(text)

        self.assertNotIn("info@example.com", result)
        self.assertNotIn("09123456789", result)

        self.assertIn("Founded in 2015.", result)
        self.assertIn("Time: 8:00.", result)

    def test_preserve_normal_text(self):

        text = "Hello! This is a normal sentence."

        self.assertEqual(remove_contacts(text), text)


if __name__ == "__main__":
    unittest.main()
