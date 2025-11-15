import re

EMAIL_REGEX = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

def is_valid_email(email: str) -> bool:
    return re.match(EMAIL_REGEX, email) is not None

def extract_domain(email: str) -> str | None:
    if not is_valid_email(email):
        return None
    try:
        return email.split('@')[1]
    except IndexError:
        return None

def extract_username(email: str) -> str | None:
    if not is_valid_email(email):
        return None
    try:
        return email.split('@')[0]
    except IndexError:
        return None

def find_emails_in_file(path: str) -> list[str]:
    emails_found = []
    email_pattern = re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')
    try:
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
            emails_found = email_pattern.findall(content)
    except FileNotFoundError:
        print(f"Erreur : '{path}' non trouvé.")
    
    # On re-valide au cas où la regex simple a capturé des faux positifs
    return [email for email in emails_found if is_valid_email(email)]