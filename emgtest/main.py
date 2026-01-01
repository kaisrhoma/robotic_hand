import sys
import serial
import serial.tools.list_ports
import numpy as np
from PyQt5.QtWidgets import *
from PyQt5.QtCore import QTimer
import pyqtgraph as pg

from emg_processing import extract_features
from emg_model import EMGModel


class EMGApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("EMG Calibration & Training")
        self.resize(900, 600)

        # Serial Connection
        self.ser = None
        self.emg_buffer = []

        # Machine Learning Model
        self.model = EMGModel()

        # Main Layout
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        # ============================
        #  TOP PANEL: Port Settings
        # ============================
        top_panel = QHBoxLayout()

        # Port selection
        self.port_box = QComboBox()
        for p in serial.tools.list_ports.comports():
            self.port_box.addItem(p.device)

        # Baud rate selection
        self.baud_box = QComboBox()
        self.baud_box.addItems(["9600", "115200"])

        # Connect button
        self.connect_btn = QPushButton("Connect")
        self.connect_btn.clicked.connect(self.connect_serial)

        top_panel.addWidget(QLabel("Port:"))
        top_panel.addWidget(self.port_box)
        top_panel.addWidget(QLabel("Baud:"))
        top_panel.addWidget(self.baud_box)
        top_panel.addWidget(self.connect_btn)

        self.layout.addLayout(top_panel)

        # ============================
        #    GRAPH AREA
        # ============================
        self.graph = pg.PlotWidget()
        self.graph.setTitle("EMG Signal")
        self.graph.setYRange(0, 1023)
        self.curve = self.graph.plot()
        self.layout.addWidget(self.graph)

        # ============================
        #  RECORDING BUTTONS
        # ============================
        buttons_layout = QHBoxLayout()

        self.rest_btn = QPushButton("Record Rest")
        self.rest_btn.clicked.connect(lambda: self.record_gesture("rest"))

        self.gesture_btn = QPushButton("Record Gesture")
        self.gesture_btn.clicked.connect(lambda: self.record_gesture("gesture"))

        self.train_btn = QPushButton("Train Model")
        self.train_btn.clicked.connect(self.train_model)

        buttons_layout.addWidget(self.rest_btn)
        buttons_layout.addWidget(self.gesture_btn)
        buttons_layout.addWidget(self.train_btn)

        self.layout.addLayout(buttons_layout)

        # ============================
        #   LIVE PREDICTION LABEL
        # ============================
        self.pred_label = QLabel("Prediction: ---")
        self.pred_label.setStyleSheet("font-size: 22px; font-weight: bold; padding: 10px;")
        self.layout.addWidget(self.pred_label)

        # ============================
        #   TIMER (READ SERIAL)
        # ============================
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_signal)
        self.timer.start(20)

    # =====================================
    #      CONNECT TO SERIAL PORT
    # =====================================
    def connect_serial(self):
        try:
            port = self.port_box.currentText()
            baud = int(self.baud_box.currentText())
            self.ser = serial.Serial(port, baud, timeout=0.1)
            self.connect_btn.setText("Connected")
            self.connect_btn.setEnabled(False)
        except:
            QMessageBox.critical(self, "Error", "Failed to connect to device!")

    # =====================================
    #      READ + PLOT EMG SIGNAL
    # =====================================
    def update_signal(self):
        if self.ser:
            try:
                line = self.ser.readline().strip()
                if line:
                    value = int(line)

                    # Buffer management
                    self.emg_buffer.append(value)
                    if len(self.emg_buffer) > 800:
                        self.emg_buffer.pop(0)

                    # Update graph
                    self.curve.setData(self.emg_buffer)

                    # Live classification
                    if self.model.trained and len(self.emg_buffer) >= 200:
                        window = np.array(self.emg_buffer[-200:])
                        feats = extract_features(window)
                        pred = self.model.predict([feats])
                        self.pred_label.setText(f"Prediction: {pred[0]}")

            except:
                pass

    # =====================================
    #      RECORD FEATURE WINDOW
    # =====================================
    def record_gesture(self, name):
        if len(self.emg_buffer) < 200:
            QMessageBox.warning(self, "Warning", "Signal window too short!")
            return

        window = np.array(self.emg_buffer[-200:])
        feats = extract_features(window)

        import csv
        with open(f"data/{name}.csv", "a", newline='') as f:
            writer = csv.writer(f)
            writer.writerow([name] + list(feats))

        QMessageBox.information(self, "Saved", f"{name} sample recorded!")

    # =====================================
    #        TRAIN THE MODEL
    # =====================================
    def train_model(self):
        try:
            self.model.train_from_folder("data")
            QMessageBox.information(self, "Success", "Model trained successfully!")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))


# =============================================
#                 MAIN ENTRY
# =============================================
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = EMGApp()
    window.show()
    sys.exit(app.exec_())


