from datetime import datetime

def parse_log(line):
    ts, b, s, e = line.split("|")
    return {
        "timestamp": datetime.fromisoformat(ts.strip()),
        "board_id": int(b.split("=")[1].strip()),
        "switch_id": s.split("=")[1].strip(),
        "event": e.split("=")[1].strip()
    }