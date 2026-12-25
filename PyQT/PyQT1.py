from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QApplication, QMainWindow
import sys


class Win(QMainWindow) :
    def __init__(self) :
        super(Win, self).__init__()

        self.setWindowTitle("Log")
        self.setFixedSize(400, 600)
        #self.setGeometry(x, y, широта, высота)

        self.lab = QtWidgets.QLabel("Сегодня у меня день рождения.(25.12.2026)\nСегодня день рождения Артёма.(11.01.2027)", self)
        self.lab.move(200, 300)
        # self.lab.adjustSize()
        # self.lab.setFixedWidth(int)
        self.lab.show()

        self.btn = QtWidgets.QPushButton(self)
        self.btn.setText("Дальше >>>")
        self.btn.move(300, 500)
        self.btn.show()
        self.btn.clicked.connect(self.cmd)
    def cmd(self) :
        print("Загружаю...")

def application() :
    app = QApplication(sys.argv)
    window = Win()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    application()
