# predict_model.py
import joblib

class EMGPredictor:
    def __init__(self, model_file="emg_model.pkl"):
        self.model = joblib.load(model_file)

    def predict(self, values):
        return self.model.predict([values])[0]
