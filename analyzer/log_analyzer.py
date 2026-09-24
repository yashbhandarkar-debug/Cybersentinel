import re
from datetime import datetime
LOG_FILE = "/var/log/auth.log"
def analyze_log(file_path):
    failed_login = []
    successful_login = []

    try:
        with open(file_path, "r", errors="ignore") as file:
            for line in file:
                # Failed SSH login
                failed = re.search(
                    r"Failed password for (?:invalid user )?(\S+) from (\d+\.\d+\.\d+\.\d+)",
                    line
                )
                if failed:
                    username = failed.group(1)
                    ip = failed.group(2)

                    failed_login.append({
                        "username" : username,
                        "ip" : ip,
                        "event" : "Failed_login",
                        "timestamp": datetime.now().isoformat()
                    })

                success = re.search(
                    r"accepted (?:password | publickey) for (\S+) from (\d+\.\d+\.\d+\.\d+)",
                    line
                )
                if success :
                    username = success.group(1)
                    ip = success.group(2)
                    successful_login.append({
                        "username": username,
                        "ip": ip,
                        "event": "SUCCESSFUL_LOGIN",
                        "timestamp": datetime.now().isoformat()
                    })

    except FileNotFoundError:
        print(f"[!] Log file not found{file_path}")
        return
    print("\n==== CyberSentinel log analyzer ====")

    print(f"\nFailed logins: {len(failed_login)}")
    print(f"\nsuccessful logins: {len(successful_login)}")

    if failed_login:
        print(f"\n--- Failed logins attempts---")

        for event in failed_login:
            print(
                f"[!] { event['username']}"
                f"from {event['ip']}"

            )
    if successful_login:
        print(f"\n--- successful logins ---")

        for event in successful_login:
            print(
                f"[+]{event['username']}"
                f"from {event['ip']}"

            )
if __name__ == "__main__":
    analyze_log(LOG_FILE)




