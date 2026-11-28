events = [
    {"source_ip": "192.0.2.10", "outcome": "failure"},
    {"source_ip": "192.0.2.10", "outcome": "success"},
    {"source_ip": "198.51.100.8", "outcome": "failure"},
]
failed_sources = {event["source_ip"] for event in events if event["outcome"] == "failure"}
print(f"Unique sources with failures: {sorted(failed_sources)}")
