import random
import sys

from PyQt6.QtWidgets import QApplication, QWidget, QLabel
from PyQt6.QtCore import QTimer, Qt

nums = []
max = 15
yeah=3

if yeah==0:
    for i in range(max+1):
        hello = random.randint(1,100)
        nums.append(hello)
elif yeah==1:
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
    nums = list(range(1, max + 1))
    random.shuffle(nums)

print("here Nums")
input(nums)

def Unsorter(Nums):
    sort = 0
    for i in range(len(Nums)):
        for j in range(i+1,len(Nums)):
            if Nums[i] <= Nums[j]:
                sort +=1
            else:
                return False
    return True


def Marko(Nums):
    #note, ts is actually exchange sort but its MINE, I inevnended it, niot Joihn Exchange, iuts NIMNE!!!!!!!!!!!!!!! 🤑🤑இஇ
    print("Sorting")
    print("     ", Nums)
    steps = 0
    for i in range(len(Nums)):
        for j in range(i+1,len(Nums)):
            if Nums[i] > Nums[j]:
                Nums[i],Nums[j] = Nums[j], Nums[i]
                print("     ", Nums)
                steps += 1
    print("steps: ", steps)
    return Nums

def Select(Nums):
    print("Sorting")
    print("     ", Nums)
    steps = 0
    for i in range(len(Nums)):
        minNum = i
        for j in range(i+1,len(Nums)):
            if Nums[j] < Nums[minNum]:
                minNum = j
        Nums[i],Nums[minNum] = Nums[minNum], Nums[i]
        print("     ", Nums)
        steps += 1
    print("steps: ", steps)
    return Nums

def Bubble(Nums):
    print("Sorting")
    print("     ", Nums)
    steps = 0
    for i in range(len(Nums)-1):
        for j in range(len(Nums)-i-1):
            if Nums[j] > Nums[j+1]:
                Nums[j], Nums[j+1] = Nums[j+1], Nums[j]
                print("     ", Nums)
                steps += 1
    print("steps: ", steps)
    return Nums

def Bogo(Nums):
    print("Sorting")
    print("     ", Nums)
    steps = 0
    while not Unsorter(Nums):
        random.shuffle(Nums)
        print("     ", Nums)
        steps+=1
    print("steps: ", steps)
    return Nums

def Nothing(Nums):
    print("Sorting")
    print("     ", Nums)
    steps = 0
    print("steps: ", steps)
    return Nums

def Epstein(Nums):
    print("Sorting")
    print("     ", Nums)
    steps = 0
    i = 0
    while i < len(Nums):

        if Nums[i] >= 18:
            Nums.pop(i)
            
            print("     ", Nums)

            steps += 1
        else:
            i+=1
    print("steps: ", steps)
    return Nums

def Thanos(Nums):
    print("Sorting")
    print("     ", Nums)
    steps = 0
    while not Unsorter(Nums):
        HalfLen = len(Nums) //2
        random.shuffle(Nums)
        Nums = Nums[:HalfLen]
        HalfLen //= 2
        print("     ", Nums)
        steps += 1
    print("steps: ", steps)
    return Nums
def SixtySeven(Nums):
    print("Sorting")
    print("     ", Nums)
    steps = 0
    for i in range(len(Nums)):
        if Nums[i] != 67:
            Nums[i]= 67
            print("     ", Nums)
            steps += 1
    print("steps: ", steps)
    return Nums

nums = Bogo(nums)

print("Finished Product:")
input(nums)

if Unsorter(nums):
    print("sorted!")
else:
    print("end yourself!")
