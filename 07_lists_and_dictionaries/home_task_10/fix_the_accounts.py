"""Analyze login events to report failed attempts, locked accounts, and users."""

EVENTS = [
    ("sara", "OK"),
    ("admin", "FAILED"),
    ("root", "FAILED"),
    ("admin", "FAILED"),
    ("sara", "FAILED"),
    ("admin", "OK"),
    ("omar", "OK"),
]


def count_failures(events):
    """Return a dictionary: user -> number of failed logins."""
    # semantic: start the dictionary before the loop so previous counts are not wiped
    failures = {}
    for username, outcome in events:
        if outcome == "FAILED":
            # runtime: indexing failures[username] directly raises KeyError on first failure
            failures[username] = failures.get(username, 0) + 1
    return failures


def locked_users(counts, limit=2):
    """Return a sorted list of users with at least limit failures."""
    flagged = []
    for username in counts:
        # semantic: at least limit failures means >= rather than >
        if counts[username] >= limit:
            flagged.append(username)
    # semantic: list.sort() returns None; sort in place and return the list
    flagged.sort()
    return flagged


def all_users(events):
    """Return the set of every user in events."""
    seen_users = set()
    for record in events:
        # semantic: record[0] holds the username, whereas record[1] holds the status
        seen_users.add(record[0])
    return seen_users


counts = count_failures(EVENTS)
for user in sorted(counts):
    print(f"{user}: {counts[user]} failed")
print("Locked:", ", ".join(locked_users(counts)))
users = all_users(EVENTS)
print("Users:", len(users))
print("Never failed:", ", ".join(sorted(users - set(counts))))
