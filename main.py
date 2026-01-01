# ├─ emg_reader.py       # قراءة إشارات الحساسات من ESP32
# ├─ emg_plotter.py      # عرض الإشارات بشكل حي (Realtime)
# ├─ data_collector.py   # تخزين البيانات مع التسمية (Label)
# ├─ train_model.py      # تدريب نموذج Machine Learning
# ├─ predict_model.py    # استخدام النموذج للتنبؤ بالقبض
# └─ main.py             # ملف رئيسي لتشغيل كل شيء
# main.py
from emg_reader import EMGReader
from emg_plotter import EMGPlotter
from data_collector import DataCollector

def main():
    port = input("Enter ESP32 COM port (e.g., COM3): ")
    label = input("Enter finger label (0-6, 6=full fist): ")

    reader = EMGReader(port)
    plotter = EMGPlotter()
    collector = DataCollector()

    print("Press Ctrl+C to stop recording")

    try:
        while True:
            values = reader.read_values()
            if values:
                plotter.update(values)
                collector.save(values, label)
    except KeyboardInterrupt:
        print("Stopped")
        reader.close()

if __name__ == "__main__":
    main()
