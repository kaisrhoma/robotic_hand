# emg_reader.py
import serial
import time

class EMGReader:
    def __init__(self, port='COM3', baudrate=115200):
        self.ser = serial.Serial(port, baudrate)
        time.sleep(2)  # انتظار الاتصال

    def read_values(self):
        line = self.ser.readline().decode().strip()
        values = line.split(',')
        if len(values) == 5:
            return [int(v) for v in values]
        return None

    def close(self):
        self.ser.close()
