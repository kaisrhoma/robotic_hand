from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout,QLabel,QSlider,QHBoxLayout,QLineEdit,QComboBox,QCheckBox
from PyQt5.QtCore import Qt,QTimer
import sys 
import random

from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure




class MyWindow(QWidget):
    def __init__(self):
        super().__init__()
        
        # window settings
        self.setWindowTitle("Emg Window")
        self.resize(600,700)
        
        # Canvas settings
        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)
        self.ax = self.figure.add_subplot(111)
        
        
        # empty data
        self.data = []
        
        # button Settings
        self.start_btn = QPushButton("Start")
        self.stop_btn = QPushButton("Stop")
        self.start_btn.clicked.connect(self.start_plot)
        self.stop_btn.clicked.connect(self.stop_plot)
        
        # Timer settings
        self.timer = QTimer()
        self.timer.setInterval(100) # update at every 100 ms
        self.timer.timeout.connect(self.update_plot)
        
        
        # layout of the window
        layout = QVBoxLayout()
        layout.addWidget(self.canvas)
        layout.addWidget(self.start_btn)
        layout.addWidget(self.stop_btn)
        self.setLayout(layout)
        
        
        
    def start_plot(self):
        self.timer.start()
        
        
    def stop_plot(self):
        self.timer.stop()
        
        
    def update_plot(self):
        self.data.append(random.randint(0,100))
        self.data = self.data[-100:] # save only the last 100 point
        
        
        self.ax.clear()
        self.ax.plot(self.data)
        self.ax.set_title("EMG Live Singal")
        self.canvas.draw()
            
            
            
app = QApplication(sys.argv)
window = MyWindow()
window.show()
sys.exit(app.exec_())
        




# self.slider = QSlider(Qt.Horizontal)
#         self.slider.setMinimum(0)
#         self.slider.setMaximum(100)
#         self.slider.setValue(0)

#         # تحديث الليبل عندما يتحرك السلايدر
#         self.slider.valueChanged.connect(self.on_slider_change)

# class MyWindow(QWidget):
#     def __init__(self):
#         super().__init__()
        
#         # window settings 
#         self.setWindowTitle("My first app in python language")
#         self.resize(500,400)
        
#         # input box settings
#         self.input_box = QLineEdit()
#         self.input_box.setPlaceholderText("Enter Username")
        
#         # ComboBox settings
#         self.combo = QComboBox()
#         self.combo.addItems(["Low","Medium","High","Very High"])
        
#         # CheckBox settings
#         self.check = QCheckBox("Active advanced settings")
        
#         # Button
#         self.btn = QPushButton("Read this inputs")
#         self.btn.clicked.connect(self.read_inputs)
        
#         # label settings
#         self.result_label = QLabel("")
#         self.result_label.setStyleSheet("font-size: 16px; color: blue;") 
               
#         # button settings
#         # self.btn = QPushButton()
#         # self.btn.clicked.connect(self.button_clicked)
#         # self.btn.setText("click me")
        
#         # label settings
#         # self.label = QLabel("The slider value is : ")
#         # self.label.setStyleSheet("font-size: 18px;")
        
#         # slider settings
#         # self.slider = QSlider(Qt.Horizontal)
#         # self.slider.setMinimum(0)
#         # self.slider.setMaximum(100)
#         # self.slider.setValue(0)
#         # self.slider.valueChanged.connect(self.on_slider_changed)
        
#         # layout settings and add widgets to the layout in the window
#            # horazintol layout
#         top_raw = QHBoxLayout()
#         top_raw.addWidget(self.input_box)
#         top_raw.addWidget(self.combo)
        
#            # vertical layout
#         main_layout = QVBoxLayout()
#         main_layout.addLayout(top_raw)
#         main_layout.addWidget(self.check)
#         main_layout.addWidget(self.btn)
#         main_layout.addWidget(self.result_label)
#         self.setLayout(main_layout)
        
#     def read_inputs(self):
#         name = self.input_box.text()
#         level = self.combo.currentText()
#         advanced = self.check.isChecked()
        
#         self.result_label.setText(f"Name :{name} Level :{level} Advanced Settings :{advanced} ")
    
#     # def on_slider_changed(self,value):
#     #     self.label.setText(f"slider value is : {value}")
        
        
    
    
# app = QApplication(sys.argv)
# window = MyWindow()
# window.show()
# sys.exit(app.exec_())
