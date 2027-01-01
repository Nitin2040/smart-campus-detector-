def check_crowd(count, threshold=20):
    if count > threshold:
        return {
            "event_type": "Crowd Alert",
            "count": count
        }
    return None