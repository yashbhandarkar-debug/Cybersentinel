from datetime import datetime

def create_alert(source,event_type,severity, description , risk_score):
    alert = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "source": source,
        "event_type": event_type,
        "severity": severity,
        "description": description,
        "risk_score": risk_score
    }
    return alert
def display_alert(alert):
    print("\n"+ "=" *60)
    print("CYBERSENTINEL")
    print("="*60)
    print(f"Timestamp:  {alert['timestamp']}")
    print(f"Source   :  {alert['source']}")
    print(f"Event Type: {alert['event_type']}")
    print(f"Severity:   {alert['severity']}")
    print(f"Risk score: {alert['risk_score']}")
    print(f"description:{alert['description']}")
    print("="*60)
if __name__== "__main__":
    test_alert= create_alert(
        source="File Monitor",
        event_type= "file_Monitor0",
        severity= "HIGH",
        description= "A monitored file was modified:",
        risk_score=75

    )

    display_alert(test_alert)






