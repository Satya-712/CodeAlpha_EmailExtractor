"""Logic for extracting valid email addresses using Regular Expressions."""
import re

EMAIL_PATTERN = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

def extract_emails(text):
    """Finds all email patterns in a string and returns a sorted list of unique emails."""
    found_emails = re.findall(EMAIL_PATTERN, text)
    # Deduplicate and sort
    unique_emails = sorted(list(set(found_emails)))
    return unique_emails