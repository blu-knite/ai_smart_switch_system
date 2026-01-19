trust = {}

def update(key, success):
    t = trust.get(key, 0.6)
    t += 0.05 if success else -0.1
    trust[key] = min(max(t,0.1),0.95)
    return trust[key]