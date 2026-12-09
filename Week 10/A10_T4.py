########################################################
# Task A10_T4
# Developer Juuso Reunamo
# Date 2026-12-09
########################################################
import sys
from A10_TLib import readValueFile

def merge(PLeft: list[int], PRight: list[int], PMerge: list[int], PAsc: bool = True) -> None:
    left = 0                #Index for the left list
    right = 0               #Index for the right list
    origIndex = 0           #Index for the original list
    while (left < len(PLeft)) and (right < len(PRight)): #Stop the loop if one of the half lists is already sorted 
        if (PAsc == True):                           #Sort in ascending order
            if (PLeft[left] <= PRight[right]):       #Compare which list has smaller values at indexes
                PMerge[origIndex] = PLeft[left]
                left += 1               # Move to the next one on the left
            else:
                PMerge[origIndex] = PRight[right]
                right += 1              # Move to the next one on the right
        else:                                        #Sort in descending order
            if (PLeft[left] >= PRight[right]):       #Compare which list has smaller value at indexes
                PMerge[origIndex] = PLeft[left]
                left += 1
            else:
                PMerge[origIndex] = PRight[right]
                right += 1
        origIndex += 1
    #Add leftover from left if there is any
    for j in range(left, len(PLeft)):
        PMerge[origIndex] = PLeft[j]
        origIndex += 1
    #Add leftover from right if there is any
    for k in range (right, len(PRight)):
        PMerge[origIndex] = PRight[k]
        origIndex += 1
    return None

def mergeSort(PValues: list[int], PAsc: bool = True) -> None:
    if (len(PValues) <= 1):             #0 and 1 length lists are already sorted
        return None
    split = len(PValues) // 2           #Get the middle of the list with floor division
    left = PValues[:split]
    right = PValues[split:]
    mergeSort(left, PAsc)               #Recursively split the lists in half 
    mergeSort(right, PAsc)              #until theres one 1 left
    merge(left,right, PValues, PAsc)    #and sort them on the way back
    return None

def main():
    valueList:list[int] = []            #List for the data to be sorted.
    print ("Program starting.")
    try:
        if (len(sys.argv) <2):          #If no filename given as via CLI
            filename = input("Insert filename: ")
        else:
            filename = sys.argv[1]
            print (f"The filename \'{filename}\' was passed via CLI.")
        readValueFile(filename, valueList)
        print (f"Raw \'{filename}\' -> {(", ".join(map(str,valueList)))}")     #Convert the integer list into a string list with map and print it using join()
        descOrAsc = input("Do you want a descending sort(y/n): ")              #Check if the user wants descending sort instead
        if (descOrAsc.lower() == "y"):
            mergeSort(valueList, False)
            print (f"Descending \'{filename}\' -> {(", ".join(map(str,valueList)))}")
        else:                                                                  #Default is ascending
            mergeSort(valueList)
            print (f"Ascending \'{filename}\' -> {(", ".join(map(str,valueList)))}")
    except FileNotFoundError:
        print (f"Error file \"{filename}\" not found.")
    except RecursionError:
        print ("Max recursions reached sorting aborted")
    valueList.clear()
    print ("Program ending.")  
    return None

if __name__ == "__main__":
    main()