# Disposable Email Checker

A small Python script that tells you whether an email address uses a disposable (temporary) domain, with the free
[Kickbox](https://open.kickbox.com/) API.

## Run it

```bash
pip install -r requirements.txt
python osint.py someone@mailinator.com
```

Only the domain is sent to the API, never the full address.

## Known issues

- It checks one thing only. "Not disposable" does not mean that the domain is safe or that the address exists.
- One address at a time.
- Planned: MX, SPF and DMARC lookups, to make it a real domain scanner.
