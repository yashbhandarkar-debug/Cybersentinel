import re
from collections import Counter

LOG_FILE = "test_auth.log"
BRUTE_FORCE_THRESHOLD = 5


def analyze_log(log_file):
    failed_logins = []
    successful_logins = []

    try:
        with open(log_file, "r") as file:
            for line in file:

                # Failed login
                if "FAILED_LOGIN" in line or "Failed password" in line:

                    ip_match = re.search(
                        r"(?:ip=|from )(\d+\.\d+\.\d+\.\d+)",
                        line
                    )

                    if ip_match:
                        failed_logins.append({
                            "ip": ip_match.group(1),
                            "event": "failed_login",
                            "raw": line.strip()
                        })

                # Successful login
                elif "SUCCESSFUL_LOGIN" in line or "Accepted password" in line:

                    ip_match = re.search(
                        r"(?:ip=|from )(\d+\.\d+\.\d+\.\d+)",
                        line
                    )

                    if ip_match:
                        successful_logins.append({
                            "ip": ip_match.group(1),
                            "event": "successful_login",
                            "raw": line.strip()
                        })

    except FileNotFoundError:
        print(f"[ERROR] Log file not found: {log_file}")
        return [], []

    return failed_logins, successful_logins


def detect_bruteforce(failed_logins, threshold=5):

    ip_counts = Counter()

    # Count failed login attempts from each IP
    for event in failed_logins:
        ip = event["ip"]
        ip_counts[ip] += 1

    print("\n===== CYBERSENTINEL =====")
    print("===== BRUTEFORCE DETECTOR =====")

    print(f"\nFailed login events: {len(failed_logins)}")
    print(f"Successful login events: {len(successful_logins)}")
    print(f"Detection threshold: {threshold}")

    print("\nIP Analysis")
    print("----------------------------")

    detected = False

    for ip, count in ip_counts.items():

        print(f"{ip} → {count} failed login(s)")

        if count >= threshold:
            detected = True

            print(
                f"[ALERT] Possible brute-force attack "
                f"from {ip} ({count} failed logins)"
            )

    if not detected:
        print("\n[+] No brute-force activity detected")


if __name__ == "__main__":

    failed_logins, successful_logins = analyze_log(LOG_FILE)

    detect_bruteforce(
        failed_logins,
        BRUTE_FORCE_THRESHOLD
    )