import sys

import requests


def get_domain(email):
    """Return the domain of an email address, or None if it does not look like one."""
    name, at, domain = email.strip().lower().rpartition("@")
    if not (name and at and "." in domain) or any(c in domain for c in "/?# "):
        return None
    return domain


def is_disposable(domain):
    response = requests.get(f"https://open.kickbox.com/v1/disposable/{domain}", timeout=10)
    response.raise_for_status()
    return response.json()["disposable"]


def main():
    email = sys.argv[1] if len(sys.argv) > 1 else input("Email: ")
    domain = get_domain(email)
    if domain is None:
        sys.exit("Not a valid email address.")

    try:
        disposable = is_disposable(domain)
    except requests.RequestException as error:
        sys.exit(f"Could not reach the Kickbox API ({type(error).__name__}).")

    if disposable:
        print(f"❌ {domain} is a disposable email domain")
    else:
        print(f"✅ {domain} is not on the disposable list")


if __name__ == "__main__":
    main()
