import re
emails = ["test@gmail.com", "hello@abc", "user@yahoo.com", "admin@site.org"]
def solve(emails):
    pattern=r"[\w_.]+@[\w_.]+\.com$"
    for email in emails:
        if re.match(pattern,email):
            yield email
print(list(solve(emails)))