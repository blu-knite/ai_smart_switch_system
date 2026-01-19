import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

models = {}

def train(key, history):
    X, y = [], []
    for i in range(len(history)-10):
        X.append(history[i:i+10])
        y.append(history[i+10])
    if not X:
        return None

    X = np.array(X).reshape(-1,10,1)
    y = np.array(y)

    model = Sequential([
        LSTM(64, input_shape=(10,1)),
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
    x = np.array(seq[-10:]).reshape(1,10,1)
    return float(model.predict(x, verbose=0)[0][0])