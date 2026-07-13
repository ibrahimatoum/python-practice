# 1
def parse_line(line):
    words = line.split()
    return words[-3], words[-1]

# 2
def get_alerts(counts):
    alerts = []
    for name, count in counts.items():
        if count >= 3:
            alerts.append(f"ALERT: possible brute force against {name}")
    return alerts

# 3
def count_failures(filename):
    counts = {}
    counts_ip = {}

    with open(filename) as file:
        for line in file:
            if "Failed" in line:
                user, ip = parse_line(line)

                if user in counts:
                    counts[user] = counts[user] + 1
                else:
                    counts[user] = 1

                if ip in counts_ip:
                    counts_ip[ip] = counts_ip[ip] + 1
                else:
                    counts_ip[ip] = 1
        return counts, counts_ip

counts, counts_ip = count_failures("auth.log")

with open("report.txt", "w") as file:
    for alert_line in get_alerts(counts):
        file.write(alert_line + "\n")

    for key, value in counts.items():
        file.write(f"{key}: {value}\n")

    for key, value in counts_ip.items():
        file.write(f"{key}: {value}\n")


