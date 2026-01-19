def resolve(prefs):
    values = list(prefs.values())
    return sum(values)//len(values)