import serial
import time
import numpy as np

# ضع هنا منفذ الإرسال من الزوج الذي أنشأته (مثلاً COM10)
PORT = "COM10"
BAUD = 115200

ser = serial.Serial(PORT, BAUD)

print("Fake EMG Generator Started...")

while True:
    # إنشاء إشارة شبه عضلية (موجة + ضوضاء)
    emg_value = int(300 + 200 * np.sin(time.time() * 5) + np.random.randint(-50, 50))

    # حصر القيم بين 0 و 1023 مثل الحساس الحقيقي
    emg_value = max(0, min(1023, emg_value))

    ser.write(f"{emg_value}\n".encode())

    time.sleep(0.01)   # كل 10ms → 100Hz Sampling
