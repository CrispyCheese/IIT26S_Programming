########################################################
# Task A10_T3
# Developer Juuso Reunamo
# Date 2026-12-06
########################################################
import sys
from A10_TLib import readValueFile

def bubbleSort(PvalueList:list[int], Pasc:bool = True)->None:
    for i in range(len(PvalueList) - 1):
        swapped = False             #Flag to check if we can end the loop early
        for j in range((len(PvalueList)- i - 1)):
            if (Pasc == True):
                if (PvalueList[j] > PvalueList[j + 1]):
                    PvalueList[j], PvalueList[j + 1] = PvalueList[j + 1], PvalueList[j]     #Swapping 
                    swapped = True
            elif (Pasc == False):
                if (PvalueList[j] < PvalueList[j + 1]):
                    PvalueList[j], PvalueList[j + 1] = PvalueList[j - 1], PvalueList[j]
                    swapped = True
        if (swapped == False):
            break
    return None

def main():
    valueList:list[int] = []
    print ("Program starting.")
    try:
        if (len(sys.argv) <2):
            filename = input("Insert filename")
        else:
            filename = sys.argv[1]
            print (f"The filename \'{filename}\' was passed via CLI.")
        readValueFile(filename, valueList)
        print (f"Raw \'{filename}\' {(", ".join(map(str,valueList)))}")
        bubbleSort(valueList)
        print (f"Ascending \'{filename}\' {(", ".join(map(str,valueList)))}")
        bubbleSort(valueList, False)
        print (f"Descending \'{filename}\' {(", ".join(map(str,valueList)))}")
    except FileNotFoundError:
        print (f"Error file \"{filename}\" not found.")
    except KeyboardInterrupt:
        print ("Keyboard interrupt exiting...")
    valueList.clear()
    print ("Program ending.")
    return None

if __name__ == "__main__":
    main()