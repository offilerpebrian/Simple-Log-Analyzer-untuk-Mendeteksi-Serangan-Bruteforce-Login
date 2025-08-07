import re
from collections import defaultdict

LOG_FILE = "sample_log/auth.log"
THRESHOLD = 3  # jumlah minimal percobaan gagal untuk dianggap mencurigakan

failed_attempts = defaultdict(int)

with open(LOG_FILE, "r") as f:
    for line in f:
        if "Failed password" in line:
            ip = re.findall(r"from (\d+\.\d+\.\d+\.\d+)", line)
            if ip:
                failed_attempts[ip[0]] += 1

print("IP mencurigakan:")
with open("output/suspected_ips.txt", "w") as out:
    for ip, count in failed_attempts.items():
        if count >= THRESHOLD:
            print(f"{ip} -> {count} attempts")
            out.write(f"{ip} -> {count} attempts\n")