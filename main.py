




from scanner.network_scanner import scan_network
from monitor.file_monitor import monitor_file, FILE_TO_MONITOR
from datetime import datetime
from alert_manager import create_alert, display_alert


def main():
    print("=" * 60)
    print("                    CYBERSENTINEL")
    print("=" * 60)

    print(f"Started at : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("Status     : ONLINE")

    print("\n[+] CyberSentinel initialized")
    print("[+] Alert Manager loaded")

    # Test Alert Manager
    alert = create_alert(
        source="Main",
        event_type="system_test",
        severity="LOW",
        description="CyberSentinel Alert Manager is working",
        risk_score=10
    )

    display_alert(alert)
    print("\n[+] Starting File Monitor...")

    event = monitor_file(FILE_TO_MONITOR)

    if event:
        alert = create_alert(
            source=event["source"],
            event_type=event["event_type"],
            severity=event["severity"],
            description=event["description"],
            risk_score=event["risk_score"]
        )

        display_alert(alert)

    print("\n[+] Starting Network Scanner...")

    target = input("Enter IP address to scan: ")

    scan_result = scan_network(target)

    if scan_result:
        print("\n[+] Network scan completed")
        print("[+] Target:", scan_result["target"])
        print("[+] Open ports:", scan_result["open_ports"])
        print("[+] Risk level:", scan_result["risk_level"])



if __name__ == "__main__":
    main()

