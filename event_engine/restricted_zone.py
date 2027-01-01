def check_restricted_zone(person_id, inside_zone, camera_id):
    if inside_zone:
        return {
            "event_type": "Restricted Zone Intrusion",
            "person_id": person_id,
            "camera": camera_id
        }
    return None