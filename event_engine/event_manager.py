from datetime import datetime

events = []
def add_event(event):
    if event is None:
        return
    record = {
        "event_type": event["event_type"],
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        **event
    }
    events.append(record)
    print(record)
def get_events():
    return events