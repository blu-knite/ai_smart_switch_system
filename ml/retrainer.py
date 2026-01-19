from ml.lstm_predictor import train

def retrain(key, history):
    print(f"Retraining model for {key}")
    train(key, history)