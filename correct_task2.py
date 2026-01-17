import re

def count_valid_emails(emails):
    if not emails:
        return 0

    count = 0
    email_pattern = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

    for email in emails:
        if isinstance(email, str) and email_pattern.match(email):
            count += 1

    return count
