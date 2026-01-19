from config import POWER_RATING

def energy(duration, switch_id):
    return duration * POWER_RATING.get(switch_id, 100) / 3600