"""Switch between saved agy (Antigravity CLI) accounts when the quota runs out.

Credentials stay in the macOS Keychain. Each saved account is stored as a
generic password (service "agy-switch", account = email). The CLI's own
item (service "gemini", account "antigravity") is swapped on switch.
"""

import json
import os
import re
import subprocess
import sys

REAL_AGY = os.path.expanduser("~/.local/bin/agy")
CLI_SERVICE = "gemini"
CLI_ACCOUNT_DEFAULT = "antigravity-unified"  # used when the CLI is signed out and no entry exists
STORE_SERVICE = "agy-switch"
ACCOUNTS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "accounts.json")
EXHAUSTED_AT = 0.0


def security(*args, check=True):
    return subprocess.run(["security", *args], capture_output=True, text=True, check=check)


def cli_account():
    """Keychain account name the agy CLI currently uses (it has changed before)."""
    out = security("find-generic-password", "-s", CLI_SERVICE, check=False).stdout
    m = re.search(r'"acct"<blob>="([^"]+)"', out)
    return m.group(1) if m else CLI_ACCOUNT_DEFAULT


def read_cli_secret():
    return read_secret(CLI_SERVICE, cli_account())


def write_cli_secret(secret):
    write_secret(CLI_SERVICE, cli_account(), secret)


def read_secret(service, account):
    return security("find-generic-password", "-s", service, "-a", account, "-w").stdout.rstrip("\n")


def write_secret(service, account, secret):
    security("add-generic-password", "-s", service, "-a", account, "-w", secret, "-U")


def load_accounts():
    if not os.path.exists(ACCOUNTS_FILE):
        return []
    with open(ACCOUNTS_FILE) as f:
        return json.load(f)


def save_accounts(accounts):
    with open(ACCOUNTS_FILE, "w") as f:
        json.dump(accounts, f, indent=2)


def current_email():
    out = subprocess.run([REAL_AGY, "login", "--status"], capture_output=True, text=True).stdout
    m = re.search(r"Signed in as (\S+)", out)
    return m.group(1) if m else None


def quota_exhausted(usage_json):
    """True when any bucket of the usage report is at or below EXHAUSTED_AT."""
    groups = usage_json.get("command", {}).get("data", {}).get("groups", [])
    fractions = [b["remaining_fraction"] for g in groups for b in g.get("buckets", [])
                 if "remaining_fraction" in b]
    return bool(fractions) and min(fractions) <= EXHAUSTED_AT


def read_usage():
    out = subprocess.run([REAL_AGY, "usage", "--json"], capture_output=True, text=True).stdout
    return json.loads(out)


def save_current():
    email = current_email()
    if not email:
        sys.exit("agy-switch: not signed in; run 'agy login' first")
    write_secret(STORE_SERVICE, email, read_cli_secret())
    accounts = load_accounts()
    if email not in accounts:
        accounts.append(email)
        save_accounts(accounts)
    return email


def use(email):
    write_cli_secret(read_secret(STORE_SERVICE, email))


def next_account(accounts, current):
    others = [a for a in accounts if a != current]
    return others[0] if others else None


def choose_account():
    accounts = load_accounts()
    if not accounts:
        sys.exit("agy-switch: no saved accounts; run 'agy-switch add' first")
    current = current_email()
    for i, a in enumerate(accounts, 1):
        print(f"  {i}) {a}{'  (active)' if a == current else ''}")
    try:
        choice = int(input("select account number: "))
        return accounts[choice - 1]
    except (ValueError, IndexError):
        sys.exit("agy-switch: invalid selection")


def cmd_add():
    current = current_email()
    if current:
        save_current()
        subprocess.run([REAL_AGY, "logout"], check=True)
    subprocess.run([REAL_AGY, "login"], check=True)
    email = save_current()
    print(f"saved {email}")


def cmd_status():
    current = current_email()
    print(f"current: {current}")
    for a in load_accounts():
        print(f"  saved: {a}{'  (active)' if a == current else ''}")


def cmd_run(args):
    accounts = load_accounts()
    current = current_email()
    if current and current not in accounts:
        current = save_current()
    try:
        exhausted = quota_exhausted(read_usage())
    except (subprocess.SubprocessError, ValueError):
        exhausted = False
    if exhausted:
        target = next_account(accounts, current)
        if target is None:
            sys.exit("agy-switch: quota exhausted and no other saved account")
        use(target)
        print(f"agy-switch: quota exhausted on {current}, switched to {target}", file=sys.stderr)
    os.execv(REAL_AGY, [REAL_AGY, *args])


def main(argv):
    if not argv:
        sys.exit("usage: agy_switch.py add|save|status|run [agy args...]")
    cmd, rest = argv[0], argv[1:]
    if cmd == "add":
        cmd_add()
    elif cmd == "save":
        print(f"saved {save_current()}")
    elif cmd == "use":
        email = rest[0] if rest else choose_account()
        use(email)
        print(f"using {email}")
    elif cmd == "status":
        cmd_status()
    elif cmd == "run":
        cmd_run(rest)
    else:
        sys.exit(f"agy-switch: unknown command {cmd}")


if __name__ == "__main__":
    main(sys.argv[1:])
