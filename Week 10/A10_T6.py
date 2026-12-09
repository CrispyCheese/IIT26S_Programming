########################################################
# Task A10_T6
# Developer Juuso Reunamo
# Date 2026-12-09
########################################################
import copy
import time
from typing import Callable
from A10_ELib import quickSort, partition

def measureSortingTime(PsortAlgorithm:Callable, Pvalues:list[int]):
    start = time.perf_counter_ns()      #Start time
    PsortAlgorithm(Pvalues)
    end = time.perf_counter_ns()        #Stop time
    totalTime = end - start
    return totalTime

def askChoice(Pprompt:str, PchoiceAmount:int)->int:
    while True:
        try:
            num = int(input(f"{Pprompt}: "))
            break
        except ValueError:
            print (f"Unknown choice please input numbers 0-{PchoiceAmount}")
    return num

def readValueFile(Pfilename:str, Pcontent:list[int]):
    Pcontent.clear()            #Clear out the previous data
    with open(Pfilename, "r", encoding="utf-8") as file:
        for line in file:
            try:
                if (len(line.strip()) > 0):
                    Pcontent.append(int(line.rstrip()))
            except ValueError:
                print (f"line \"{line}\" in \"{Pfilename}\" is not convertible to integer skipping")
                continue
    return None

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

def writeLines(Pfilename:str, Pdata:list[str]):
    with open(Pfilename, "w", encoding="utf-8") as file:
        for i in range(len(Pdata)):
            file.write(Pdata[i] + "\n")
    return None

def main():
    valueList:list[int] = []
    results: list[str] = []
    print ("Program starting.")
    while True:
        try:
            print ("Options:")
            print ("1 - Read dataset values\n2 - Measure speeds\n3 - Save results\n0 - Exit")
            userChoice = askChoice("Your choice", 3)
            if (userChoice == 0):
                print ("Exiting...\n")
                break
            elif (userChoice == 1):
                filename = input("Insert filename: ")
                readValueFile(filename, valueList)
                print()
            elif (userChoice == 2):
                if (len(valueList) == 0):
                    raise Exception("No data to sort read values first")
                else:
                    builtIn = "Built-in sorted: " + str(measureSortingTime(sorted, copy.deepcopy(valueList))) + " ns"
                    print (builtIn)
                    results.append(builtIn)
                    bubble = "Bubblesort: " + str(measureSortingTime(bubbleSort, copy.deepcopy(valueList))) + " ns"
                    print (bubble)
                    results.append(bubble)
                    quick = "Quicksort: " + str(measureSortingTime(quickSort, copy.deepcopy(valueList))) + " ns"
                    print (quick)
                    results.append(quick)
                    print()
            elif (userChoice == 3):
                saveName = input("Insert results filename: ")
                writeLines(saveName, results)
                print ()
            else:
                print ("Unknown choice!")                     
        except FileNotFoundError:
            print (f"File \"{filename}\" not found!")
        except Exception as e:
            print (e)
    valueList.clear()
    results.clear()
    print ("Program ending.")
    return None

if __name__ == "__main__":
    main()