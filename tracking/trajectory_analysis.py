from collections import defaultdict
trajectories = defaultdict(list)
def update_trajectory(track_id, center):
    trajectories[track_id].append(center)
    return trajectories[track_id]