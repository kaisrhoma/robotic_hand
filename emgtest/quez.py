from PyQt5.QtWidgets import QApplication,QWidget,QHBoxLayout,QVBoxLayout,QPushButton
import sys
from PyQt5.QtCore import Qt,QTimer
from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
import random


class MyWindow(QWidget):
    def __init__(self):
        super().__init__()
        
        # data
        self.data = []
        
        
        # Window settings
        self.setWindowTitle("My First App")
        self.resize(400,500)
        
        # Button settings
        self.start_btn = QPushButton("Start")
        self.stop_btn = QPushButton("Stop")
        self.start_btn.clicked.connect(self.start_plot)
        self.stop_btn.clicked.connect(self.stop_plot)
        
        
        # Canvas settings
        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)
        self.ax = self.figure.add_subplot(111)
    
        
        # Timer settings
        self.timer = QTimer()
        self.timer.setInterval(1)
        self.timer.timeout.connect(self.update_timer)
        
        
        # Layout settings
        self.layout = QVBoxLayout()
        self.layout.addWidget(self.canvas)
        self.layout.addWidget(self.start_btn)
        self.layout.addWidget(self.stop_btn)
        self.setLayout(self.layout)
        
    def start_plot(self):
        self.timer.start()
        
    def stop_plot(self):
        self.timer.stop()
        
    def update_timer(self):
        self.data.append(random.randint(0,100))
        self.data = self.data[-100:]
        
        self.ax.clear()
        self.ax.plot(self.data)
        self.ax.set_title("EMG senser Reads in Real time")
        self.canvas.draw()

app = QApplication(sys.argv)
window = MyWindow()
window.show()
sys.exit(app.exec_())
        
        