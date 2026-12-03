# /// script
# requires-python = ">=3.10"
# dependencies = ["dnspython"]
# ///
"""Check if Quad9 DNS resolves Spectrum's mail server names again.

Since about 2026-11-03, Quad9 (9.9.9.9 and 9.9.9.10) returns SERVFAIL for
mail.twc.com, so Thunderbird users who use Quad9 for DNS cannot connect to
their Spectrum mail account. Cloudflare (1.1.1.1) and Google (8.8.8.8) resolve
it to 47.43.26.4. See issues #101 (the recheck) and #102 (the email to Quad9).

Usage:

    uv run scripts/quad9_check.py

The script asks each resolver for the A record of each name and prints one
line per pair. If every Quad9 line for mail.twc.com shows an address, Quad9 is
fixed. It exits 1 while any Quad9 lookup of mail.twc.com fails, so that a
shell loop or a workflow can test the result. It sends about 20 small DNS
queries and makes no other network calls.
"""

import sys

import dns.resolver

RESOLVERS = [
    ("Quad9", "9.9.9.9"),
    ("Quad9", "9.9.9.10"),
    ("Cloudflare", "1.1.1.1"),
    ("Google", "8.8.8.8"),
]
# mail.twc.com is the name that users need. twc.com and rr.com show that the
# whole zone fails on Quad9. mobile.charter.net is a Spectrum name that Quad9
# resolves, as a control.
NAMES = ["mail.twc.com", "twc.com", "rr.com", "mobile.charter.net"]


def lookup(server, name):
    """Return the addresses as text, or 'FAILED: <reason>'."""
    r = dns.resolver.Resolver(configure=False)
    r.nameservers = [server]
    r.lifetime = 5
    try:
        return ", ".join(a.to_text() for a in r.resolve(name, "A"))
    except Exception as e:  # SERVFAIL arrives as NoNameservers
        return f"FAILED: {type(e).__name__}"


def main():
    quad9_broken = False
    for name in NAMES:
        for label, server in RESOLVERS:
            result = lookup(server, name)
            print(f"{name:20} {label:10} {server:9} {result}")
            if label == "Quad9" and name == "mail.twc.com" and result.startswith("FAILED"):
                quad9_broken = True
    print()
    print("Quad9 still fails for mail.twc.com." if quad9_broken
          else "Quad9 resolves mail.twc.com.")
    return 1 if quad9_broken else 0


if __name__ == "__main__":
    sys.exit(main())
