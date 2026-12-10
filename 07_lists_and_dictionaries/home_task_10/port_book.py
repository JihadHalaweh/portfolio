"""Look up common network ports and track unknown ports entered by the user."""

SERVICES = {
    22: "ssh",
    25: "smtp",
    53: "dns",
    80: "http",
    443: "https",
}


def describe(port):
    """Return the service name for port, or 'unknown' if not in SERVICES."""
    return SERVICES.get(port, "unknown")


known_ports = []
unknown_ports = []

while True:
    entry = input("Port (or done): ").strip()
    if entry == "done":
        break
    if not entry.isdigit():
        print("Not a number.")
        continue

    port_num = int(entry)
    label = describe(port_num)
    print(f"{port_num}: {label}")
    if label == "unknown":
        unknown_ports.append(port_num)
    else:
        known_ports.append(port_num)

print(f"Known: {len(known_ports)}, Unknown: {len(unknown_ports)}")
print(f"Unknown ports: {sorted(unknown_ports)}")
