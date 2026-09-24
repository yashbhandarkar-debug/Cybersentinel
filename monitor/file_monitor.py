
import hashlib
import time
import os
from pathlib import Path

FILE_TO_MONITOR = Path(__file__).parent / "test_files" / "test.txt"


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            while chunk := file.read(4096):
                sha256.update(chunk)

        return sha256.hexdigest()

    except FileNotFoundError:
        print("[ERROR] File not found")
        return None


def monitor_file(file_path):
    print("=" * 50)
    print(" CYBERSENTINEL FILE MONITOR")
    print("=" * 50)

    if not os.path.exists(file_path):
        print(f"[ERROR] File not found: {file_path}")
        return None

    original_hash = calculate_hash(file_path)

    print(f"[+] Monitoring : {file_path}")
    print(f"[+] Baseline   : {original_hash}")
    print("[+] Monitoring started....")
    print("[+] Press CTRL+C to stop.\n")

    try:
        while True:
            time.sleep(2)

            current_hash = calculate_hash(file_path)

            if current_hash is None:
                continue

            if current_hash != original_hash:

                print("\n[!] FILE MODIFICATION DETECTED")

                event = {
                    "source": "File Monitor",
                    "event_type": "file_modified",
                    "severity": "HIGH",
                    "description": f"Monitored file was modified: {file_path}",
                    "risk_score": 80
                }

                original_hash = current_hash

                return event

    except KeyboardInterrupt:
        print("\n[+] File monitoring stopped.")
        return None


if __name__ == "__main__":
    monitor_file(FILE_TO_MONITOR)

