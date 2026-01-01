# data_collector.py
import csv

class DataCollector:
    def __init__(self, filename="emg_training.csv"):
        self.filename = filename

    def save(self, values, label):
        with open(self.filename, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(values + [label])
