import random
import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel
from PyQt6.QtCore import QTimer, Qt

nums = []
Max = 15
yeah = 3

if yeah:
    for i in range(Max + 1):
        hello = random.randint(1, 100)
        nums.append(hello)
elif not yeah:
    Chosen = True
    while not Chosen:
        thingy = input()
        if thingy == "":
            Chosen = True
        else:
            try:
                try:
                    nums.append(int(thingy))
                except:
                    nums.append(float(thingy))
            except:
                print("")
else:
    nums = list(range(1, Max + 1))
    random.shuffle(nums)

class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("thing")
        self.setGeometry(100, 100, 500, 500)
        self.setFixedSize(500, 600)
        self.show()

        def MakeNums(self):
            for i in range(len(nums)):
                Number(nums[i], i, nums, self)
        MakeNums(self)

class Number():
    def __init__(self, Num, Index, List, window):
        self.parent = window
        self.list = List
        unitX = self.parent.width() / len(self.list)
        unitY = self.parent.height() / max(self.list)
        self.num = Num
        self.index = Index
        self.label = QLabel()
        self.label.setStyleSheet("""
                border: 2px solid black;
                background-color: white
            """)
        self.label.setGeometry(int(unitX * Index), 0, int(unitX), int(unitY * Num))
        self.label.move(int(unitX * Index), window.height() - int(unitY * Num))


    def DisplayNum(self):
        return

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Window()
    sys.exit(app.exec())