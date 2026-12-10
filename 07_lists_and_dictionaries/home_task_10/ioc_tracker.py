"""Track indicators of compromise (IOCs) in a login log."""

ALERT_LIMIT = 3

LOG = [
    ("09:01", "OK", "sara", "192.0.2.5"),
    ("09:02", "FAILED", "admin", "192.0.2.7"),
    ("09:03", "FAILED", "root", "192.0.2.7"),
    ("09:04", "FAILED", "admin", "203.0.113.9"),
    ("09:05", "OK", "omar", "198.51.100.4"),
    ("09:06", "FAILED", "admin", "192.0.2.7"),
    ("09:07", "FAILED", "sara", "198.51.100.4"),
    ("09:08", "OK", "lina", "192.0.2.5"),
    ("09:09", "FAILED", "root", "203.0.113.9"),
    ("09:10", "FAILED", "guest", "192.0.2.7"),
]

BLOCKLIST = {"203.0.113.9", "198.51.100.66"}
watchlist = set()


def failed_events():
    """Return a list of the FAILED event tuples in LOG."""
    failed = []
    for record in LOG:
        if record[1] == "FAILED":
            failed.append(record)
    return failed


def count_by_ip(events):
    """Return a dictionary mapping each IP address to its event count."""
    ip_counts = {}
    for record in events:
        addr = record[3]
        ip_counts[addr] = ip_counts.get(addr, 0) + 1
    return ip_counts


def users_of(events):
    """Return a set of all usernames found in events."""
    names = set()
    for record in events:
        names.add(record[2])
    return names


def group_by_user(events):
    """Return a dictionary mapping each user to a list of distinct IPs."""
    user_ips = {}
    for record in events:
        username = record[2]
        addr = record[3]
        if username not in user_ips:
            user_ips[username] = []
        if addr not in user_ips[username]:
            user_ips[username].append(addr)
    return user_ips


def top_ip(counts):
    """Return (ip, count) with the largest count; first sorted IP wins ties."""
    top_addr = ""
    top_hits = 0
    for addr in sorted(counts):
        if counts[addr] > top_hits:
            top_addr = addr
            top_hits = counts[addr]
    return (top_addr, top_hits)


def show_summary():
    """Display overall event, failure, unique IP, and failed-user totals."""
    failed = failed_events()
    unique_ips = set()
    for record in LOG:
        unique_ips.add(record[3])

    print(f"Events: {len(LOG)}")
    print(f"Failed: {len(failed)}")
    print(f"Unique IPs: {len(unique_ips)}")
    print(f"Users with failures: {', '.join(sorted(users_of(failed)))}")


def show_counts():
    """Display failure counts per IP in sorted order with alerts and top IP."""
    counts = count_by_ip(failed_events())
    for addr in sorted(counts):
        tag = " ALERT" if counts[addr] >= ALERT_LIMIT else ""
        print(f"{addr}: {counts[addr]}{tag}")
    winner_ip, winner_count = top_ip(counts)
    print(f"Top: {winner_ip} ({winner_count})")


def show_user(user):
    """Display failure count and source IPs for a single user."""
    failed = failed_events()
    grouped = group_by_user(failed)
    query = user.strip().lower()

    found_user = ""
    for username in grouped:
        if username.lower() == query:
            found_user = username
            break

    if not found_user:
        print(f"No failures for {user.strip()}.")
        return

    total_fails = 0
    for record in failed:
        if record[2] == found_user:
            total_fails += 1

    print(f"{found_user}: {total_fails} failures from {', '.join(grouped[found_user])}")


def show_blocked():
    """Display block-listed IPs that appear in LOG in sorted order."""
    logged_ips = set()
    for record in LOG:
        logged_ips.add(record[3])
    hits = sorted(logged_ips & BLOCKLIST)
    print(f"Block-listed IPs seen: {', '.join(hits)}")


def watch(ip):
    """Add an IP to the watchlist and print its event count and current watchlist."""
    addr = ip.strip()
    if addr in watchlist:
        print("Already watched.")
    else:
        watchlist.add(addr)
        matches = 0
        for record in LOG:
            if record[3] == addr:
                matches += 1
        print(f"Watching {addr}: {matches} events")
    print(f"Watchlist: {', '.join(sorted(watchlist))}")


def show_menu():
    """Display the IOC tracker menu options."""
    print("IOC TRACKER")
    print("1. Summary")
    print("2. Failures by IP")
    print("3. Look up a user")
    print("4. Block-list check")
    print("5. Watch an IP")
    print("q. Quit")


show_menu()
while True:
    cmd = input("Choice: ").strip().lower()
    if cmd == "1":
        show_summary()
    elif cmd == "2":
        show_counts()
    elif cmd == "3":
        show_user(input("User: "))
    elif cmd == "4":
        show_blocked()
    elif cmd == "5":
        watch(input("IP: "))
    elif cmd == "q":
        print("Bye.")
        break
    else:
        print("Unknown choice.")
