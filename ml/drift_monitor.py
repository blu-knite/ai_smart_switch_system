errors = []

def add(err):
    errors.append(err)
    if len(errors) > 50:
        errors.pop(0)

def drifted():
    return len(errors) > 20 and sum(errors)/len(errors) > 0.5