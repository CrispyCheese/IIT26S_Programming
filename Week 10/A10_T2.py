########################################################
# Task A10_T2
# Developer Juuso Reunamo
# Date 2026-12-06
########################################################
import sys
from A10_TLib import readValueFile

def calcSum(PvalueList:list[int])->int:
    total = 0
    try:
        for i in range(len(PvalueList)):
            total += PvalueList[i]
    except IndexError:
        sys.exit("Index error in sum calculation exiting")
    return total

def calcProduct(PvalueList:list[int])->int:
    total = PvalueList[0]
    try:
        for i in range(1, len(PvalueList)):
            total *= PvalueList[i]
    except IndexError:
            sys.exit("Index error in product calculation exiting")
    return total

def main():
    data:list[int] = []
    print ("Program starting.")
    try:
        filename = input("Insert filename: ")
        readValueFile(filename, data)
        totalSum = calcSum(data)
        totalProduct = calcProduct(data)
        print (f"# --- Sum of numbers --- #\n{totalSum}\n# --- Sum of numbers --- #")
        print (f"# --- Product of numbers --- #\n{totalProduct}\n# --- Product of numbers --- #")
    
    except KeyboardInterrupt:
        print ("Keyboard interrupt exiting program!")
        sys.exit(0)
    except FileNotFoundError:
        sys.exit(f"File \"{filename}\" not found")
    except SystemExit as e:
        if not (e.code == 0):
            print (e.code)
    finally:
        data.clear()
        print ("Program ending.")

    data.clear()
    print ("Program ending.")
    return None

if __name__ == "__main__":
    main()