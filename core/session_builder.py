active = {}

def update_session(log):
    key = (log["board_id"], log["switch_id"])
    if log["event"] == "ON":
        active[key] = log["timestamp"]
    elif log["event"] == "OFF" and key in active:
        start = active.pop(key)
        duration = (log["timestamp"] - start).seconds
        return {
            "board_id": key[0],
            "switch_id": key[1],
            "start": start,
            "end": log["timestamp"],
            "duration": duration
        }