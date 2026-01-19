def security_alert(timestamp, board_id):
    hour = timestamp.hour
    return board_id == 24 and (hour < 6 or hour > 22)