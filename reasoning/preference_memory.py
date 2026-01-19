memory = {}

def update(board, pref):
    memory.setdefault(board, {}).update(pref)

def get(board):
    return memory.get(board, {})