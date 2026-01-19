import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Input, LSTM, Dense

models = {}

def train(key, history):
    if len(history) <= 10:
        return None

    X, y = [], []
    for i in range(len(history)-10):
        X.append(history[i:i+10])
        y.append(history[i+10])

    X = np.array(X).reshape(-1, 10, 1)
    y = np.array(y)

    model = Sequential([
        Input(shape=(10, 1)),
        LSTM(64),
        Dense(1)
    ])
    model.compile("adam", "mse")
    model.fit(X, y, epochs=10, verbose=0)
    models[key] = model
    return model

def predict(key, seq):
    model = models.get(key)
    if not model or len(seq) < 10:
        return None
    x = np.array(seq[-10:]).reshape(1, 10, 1)
    return float(model.predict(x, verbose=0)[0][0])
