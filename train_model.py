# train_model.py
import pandas as pd
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
import joblib

def train_model(filename="emg_training.csv"):
    df = pd.read_csv(filename, header=None)
    X = df.iloc[:, :5]
    y = df.iloc[:, 5]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

    model = SVC(kernel='rbf', probability=True)
    model.fit(X_train, y_train)

    print("Accuracy:", model.score(X_test, y_test))
    joblib.dump(model, "emg_model.pkl")
    print("Model saved as emg_model.pkl")
