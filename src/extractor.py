"""Extract valid email addresses and Iranian phone numbers from text."""
import re

EMAIL_PATTERN = (
    r"(?<![\w.+-])"
    r"[A-Za-z0-9_%+-]+(?:\.[A-Za-z0-9_%+-]+)*"
    r"@"
    r"(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+"
    r"[A-Za-z]{2,}"
    r"(?![\w.-])"
)

# Supported examples: 09123456789, +989123456789, 021-12345678, (021) 12345678.
PHONE_PATTERN = (
    r"(?<![\w+])"
    r"(?:"
    r"\+989\d{9}"
    r"|09\d{9}"
    r"|\(0\d{2,3}\)\s?\d{7,8}"
    r"|0\d{2,3}[- ]\d{7,8}"
    r")"
    r"(?!\w)"
)

def extract_emails(text):
    """Return all valid-looking email addresses in their original order."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return re.findall(EMAIL_PATTERN, text)

def extract_phones(text):
    """Return all supported Iranian phone numbers in their original order."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return re.findall(PHONE_PATTERN, text)
