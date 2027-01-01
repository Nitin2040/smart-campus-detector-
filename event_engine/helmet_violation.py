def check_helmet(person_id, helmet_detected, camera_id):
    if not helmet_detected:
        return {
            "event_type": "Helmet Violation",
            "person_id": person_id,
            "camera": camera_id
        }
    return None