
import re

# Regular Expression for valid-looking email addresses
EMAIL_PATTERN = (
    r'(?<![\w.+-])'
    r'[A-Za-z0-9_%+-]+(?:\.[A-Za-z0-9_%+-]+)*'
    r'@'
    r'(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+'
    r'[A-Za-z]{2,}'
    r'(?![\w.-])'
)

# Regular Expression for Iranian phone numbers
PHONE_PATTERN = (
    r'(?<!\w)'
    r'(?:'
    r'\+989\d{9}'
    r'|09\d{9}'
    r'|\(0\d{2,3}\)\s?\d{7,8}'
    r'|0\d{2,3}[- ]\d{7,8}'
    r')'
    r'(?!\w)'
)


def extract_emails(text):
    """
    Find email addresses in the given text.
    Returns a list of extracted emails.
    """
    emails = re.findall(EMAIL_PATTERN, text)
    return emails


def extract_phones(text):
    """
    Find valid phone number formats in the given text.
    Returns a list of extracted phone numbers.
    """
    phones = re.findall(PHONE_PATTERN, text)
    return phones
