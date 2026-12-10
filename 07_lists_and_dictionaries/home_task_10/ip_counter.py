"""Count IP address occurrences and report the most frequent IP."""


def count_ips(ips):
    """Return a dictionary mapping each IP to its occurrence count."""
    freq = {}
    for addr in ips:
        freq[addr] = freq.get(addr, 0) + 1
    return freq


def most_frequent(counts):
    """Return a (ip, count) tuple for the IP with the highest count."""
    top_addr = ""
    top_hits = 0

    for addr in sorted(counts):
        hits = counts[addr]
        if hits > top_hits:
            top_addr = addr
            top_hits = hits

    return (top_addr, top_hits)


raw_input = input("IP addresses: ")
ip_list = raw_input.split()

if not ip_list:
    print("No addresses.")
else:
    ip_counts = count_ips(ip_list)

    print("Total:", len(ip_list))
    print("Unique:", len(ip_counts))

    for addr in sorted(ip_counts):
        print(f"{addr}: {ip_counts[addr]}")

    top_addr, top_hits = most_frequent(ip_counts)
    print(f"Most frequent: {top_addr} ({top_hits})")