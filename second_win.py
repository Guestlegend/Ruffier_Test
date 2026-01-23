from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtWidgets import (
       QApplication, QWidget,
       QHBoxLayout, QVBoxLayout,
       QGroupBox, QRadioButton,
       QPushButton, QLabel, QListWidget, QLineEdit)


from instr import *
from final_win import *


class TestWin(QWidget):
    def __init__(self):
        ''' the window in which the survey is being conducted '''
        super().__init__()

        # creating and configuring graphic elements:
        self.initUI()

        #establishes connections between elements
        self.connects()

        # sets what the window will look like (label, size, location)
        self.set_appear()
        
        # start:
        self.show()
    
    def next_click(self):
        self.tw = FinalWin()
        self.hide()

    def connects(self):
        self.btn_next.clicked.connect(self.next_click)

        self.btn_test1.clicked.connect(self.start_test1)
        self.btn_test2.clicked.connect(self.start_test2)
        self.btn_test3.clicked.connect(self.start_test3)


    ''' sets what the window will look like (label, size, location) '''
    def set_appear(self):
        self.setWindowTitle(txt_title)
        self.resize(win_width, win_height)
        self.move(win_x, win_y)

    def initUI(self):
        ''' creates graphic elements '''
        #self.questionnary = AllQuestions()
        self.btn_next = QPushButton(txt_sendresults, self)
        self.btn_test1 = QPushButton(txt_starttest1, self)
        self.btn_test2 = QPushButton(txt_starttest2, self)
        self.btn_test3 = QPushButton(txt_starttest3, self)

        self.text_name = QLabel(txt_name)
        self.text_age = QLabel(txt_age)
        self.text_test1 = QLabel(txt_test1)
        self.text_test2 = QLabel(txt_test2)
        self.text_test3 = QLabel(txt_test3)
        self.text_timer = QLabel(txt_timer)

        self.line_name = QLineEdit(txt_hintname)

        self.line_age = QLineEdit(txt_hintage)

        self.line_test1 = QLineEdit(txt_hinttest1)

        self.line_test2 = QLineEdit(txt_hinttest2)

        self.line_test3 = QLineEdit(txt_hinttest3)

        self.l_line = QVBoxLayout()
        self.r_line = QVBoxLayout()
        self.h_line = QHBoxLayout()
        self.r_line.addWidget(self.text_timer, alignment = Qt.AlignCenter)
        self.l_line.addWidget(self.text_name, alignment = Qt.AlignLeft)
        self.l_line.addWidget(self.line_name, alignment = Qt.AlignLeft)
        self.l_line.addWidget(self.text_age, alignment = Qt.AlignLeft)
        self.l_line.addWidget(self.line_age, alignment = Qt.AlignLeft)
        self.l_line.addWidget(self.text_test1, alignment = Qt.AlignLeft)
        self.l_line.addWidget(self.btn_test1, alignment = Qt.AlignLeft)
        self.l_line.addWidget(self.line_test1, alignment = Qt.AlignLeft)
        self.l_line.addWidget(self.text_test2, alignment = Qt.AlignLeft)
        self.l_line.addWidget(self.btn_test2, alignment = Qt.AlignLeft)
        self.l_line.addWidget(self.text_test3, alignment = Qt.AlignLeft)
        self.l_line.addWidget(self.btn_test3, alignment = Qt.AlignLeft)
        self.l_line.addWidget(self.line_test2, alignment = Qt.AlignLeft)
        self.l_line.addWidget(self.line_test3, alignment = Qt.AlignLeft)
        self.l_line.addWidget(self.btn_next, alignment = Qt.AlignCenter)
        self.h_line.addLayout(self.l_line) 
        self.h_line.addLayout(self.r_line)       
        self.setLayout(self.h_line)

        self.timer = QTimer(self)

        # self.timer1 = 15
        # self.timer2 = 45

        self.timer.timeout.connect(self.update_timer1)
        self.time_left = 0

        # if self.btn_test1.clicked.connect(self.start_timer):
        #     self.timer.timeout.connect(self.update_timer1)
        # if self.btn_test2.clicked.connect(self.start_timer):
        #     self.timer.timeout.connect(self.update_timer1)
        

    def start_test1(self):
        self.start_timer(15)

    def start_test2(self):
        self.start_timer(45)

    def start_test3(self):
        self.start_timer(60)
    
    def start_timer(self, seconds):
        self.timer.stop()
        self.time_left = seconds
        self.update_label()
        self.timer.start(1000)  # Interval 1000ms = 1 detik
    
    def update_timer1(self):
        self.time_left -= 1
        self.text_timer.setText("00:00:" + str(self.time_left))
        if self.time_left <= 0:
            self.timer.stop()
      

    def update_label(self):
        self.text_timer.setText(f"00:00:{self.time_left:02d}")

    # def update_timer2(self):
    #     self.timer2 -= 1
    #     self.text_timer.setText(str(self.timer2))
    #     if self.timer2 <= 0:
    #         self.timer.stop()
