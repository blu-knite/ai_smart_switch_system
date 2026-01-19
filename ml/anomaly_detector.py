from config import ANOMALY_THRESHOLD

def anomaly(actual, predicted):
    if predicted is None:
        return False
    return abs(actual - predicted) > predicted * ANOMALY_THRESHOLD