from pysec.fundamentals import classify_severity, count_failed_logins

events = [
    {"source_ip": "192.0.2.10", "outcome": "failure"},
    {"source_ip": "192.0.2.10", "outcome": "success"},
    {"source_ip": "198.51.100.8", "outcome": "failure"},
]
print(f"Failed logins: {count_failed_logins(events)}")
print(f"Finding severity: {classify_severity(8.2)}")
