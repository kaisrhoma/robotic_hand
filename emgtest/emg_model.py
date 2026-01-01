import os
import numpy as np
import pandas as pd
from sklearn.svm import SVC
import joblib

class EMGModel:
    def __init__(self):
        self.model = SVC(probability=True)
        self.trained = False

    def train_from_folder(self, folder):
        data = []
        labels = []

        for file in os.listdir(folder):
            if file.endswith(".csv"):
                df = pd.read_csv(os.path.join(folder, file), header=None)
                labels += list(df.iloc[:,0])
                data += df.iloc[:,1:].values.tolist()

        if len(data) == 0:
            raise Exception("No training data found in 'data' folder!")

        self.model.fit(data, labels)
        joblib.dump(self.model, "emg_model.pkl")
        self.trained = True

    def predict(self, X):
        if not self.trained:
            raise Exception("Model is not trained yet!")
        return self.model.predict(X)
