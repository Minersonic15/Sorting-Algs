import random
import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel
from PyQt6.QtCore import QTimer, Qt

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("thing")
window.setGeometry(100, 100, 500,500)
window.setFixedSize(500,600)

nums = []
Max = 15
yeah=3



if yeah==1:
    for i in range(Max+1):
        hello = random.randint(1,100)
        nums.append(hello)
elif yeah==0:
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

labels = []
unitX = window.width() / len(nums)
unitY = window.height() / max(nums)


def MakeNumbers(Num, Index):
    label = QLabel(parent=window)
    #label.setText(str(Num))
    label.setStyleSheet("""
        border: 2px solid black;
        background-color: white
    """)
    label.setGeometry(int(unitX * Index), 0, int(unitX), int(unitY*Num))
    label.move(int(unitX * Index), window.height() - int(unitY*Num))
    labels.append(label)

for i in range(len(nums)):
    MakeNumbers(nums[i],i)
    #MakeNumbersGOOON(nums[i], i)

window.show()


def Move(LabelNum, NumNum):
    labels[LabelNum].move(int(unitX * LabelNum), window.height()*0 - int(unitY*NumNum))


def sorted(Nums):
    sort = 0
    for i in range(len(Nums)):
        for j in range(i + 1, len(Nums)):
            if Nums[i] <= Nums[j]:
                sort += 1
            else:
                return False
    return True

def Marko(Nums):
    # note, ts is actually exchange sort but its MINE, I inevnended it, niot Joihn Exchange, iuts NIMNE!!!!!!!!!!!!!!! 🤑🤑இஇ
    print("Sorting")
    print("     ", Nums)
    steps = 0
    for i in range(len(Nums)):
        for j in range(i + 1, len(Nums)):
            if Nums[i] > Nums[j]:
                Nums[i], Nums[j] = Nums[j], Nums[i]
                Move(i, Nums[i])
                Move(j, Nums[j])
                print("     ", Nums)
                steps += 1
    print("steps: ", steps)
    return Nums

nums = Marko(nums)

print("Finished Product:")
print(nums)

timer = QTimer()
timer.start()

if sorted(nums):
    print("sorted!")
else:
    print("end yourself!")

app.exec()