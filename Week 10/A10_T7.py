########################################################
# Task A10_T7
# Developer Juuso Reunamo
# Date 2026-12-10
########################################################
import sys
import random
random.seed(1234)

def layMines(PMineField: list[list[int]], PMines: int):
    laidMines = 0
    while laidMines < PMines:
        rowNum = random.randint(0, len(PMineField) - 1)         #Get random row number
        row = PMineField[rowNum]                                #Copy the row
        column = random.randint(0, len(row) - 1)                #Get random column
        if (row[column] == 0):                                  #If there is no mine there already
            row[column] = 9                                     #put a mine there
            laidMines += 1                                      
            PMineField[rowNum] = row                            #Swap the modified row back into the board
    return None

def calculateNearbys(PMineField:list[list[int]])-> None:
    offset = (-1, 0, 1)                                         #Helper for indexing around a target 
    for i in range(len(PMineField)):                            #Start going through the rows
        row = PMineField[i]                                     
        for j in range(len(row)):                               #Go through a row column by column
            if (PMineField[i][j] == 9):                         #If it's a mine skip
                continue
            counter = 0
            for k in range(3):                                  #Checking cells around the current one by
                rowOffset = offset[k]                           #looping through row and column offsets
                for l in range(3):                              
                    columnOffset = offset[l]                    
                    if (rowOffset == 0 and columnOffset == 0):  #Skipping the cell which neighbors we are checking
                        continue
                    rowIndex = i + rowOffset                    #Current row position in the board
                    columnIndex = j + columnOffset              #Current column position in the board
                    if (0 <= rowIndex < len(PMineField) and 0<= columnIndex < (len(row))): #Verifying that we stay on the board
                        if (PMineField[rowIndex][columnIndex] == 9):                       #If mine is found increase counter
                            counter += 1
            PMineField[i][j] = counter                          #Add the correct count to the board       
    return None

def generateMinefield(PMineField: list[list[int]], PRows: int, PCols: int, PMines: int):
    PMineField.clear()     #Remove possible old board
    for i in range(PRows):
        PMineField.append([])
        while len(PMineField[i]) < PCols:
            PMineField[i].append(0)
    layMines(PMineField, PMines)
    calculateNearbys(PMineField)
    return None

def askChoice(Pprompt:str, PchoiceAmount:int)->int:
    while True:
        try:
            num = int(input(f"{Pprompt}: "))
            break
        except ValueError:
            print (f"Unknown choice please input numbers 0-{PchoiceAmount}")
    return num

def saveBoard(Pfilename:str, PsweeperBoard:list[list[int]]):
    with open(Pfilename, "w", encoding="utf-8") as file:
        for i in range(len(PsweeperBoard)):
            line = ", ".join(map(str,PsweeperBoard[i])) + "\n"
            file.write(line)
    return None

def main():
    board:list[list[int]] = []
    print ("Program starting.")
    while True:
        try:
            print ("Options:")
            print ("1 - Generate minesweeper board\n2 - Show generated board\n3 - Save generated board\n0 - Exit")
            userChoice = askChoice("Your choice", 3)
            if (userChoice == 0):
                print ("Exiting...\n")
                break
            elif (userChoice == 1):
                rows = int(input("Insert rows: "))
                columns = int(input("Insert columns: "))
                mines = int(input("Insert mines: "))
                generateMinefield(board, rows, columns, mines)
                print()
            elif (userChoice == 2):
                if (len(board) == 0):
                    raise Exception("No board to show please generate one first")
                else:
                    for i in range(len(board)):
                        print (f"[{", ".join(map(str,board[i]))}]")
                    print()
            elif (userChoice == 3):
                if (len(board) == 0):
                    raise Exception("No board to save please generate one first")
                saveName = input("Insert filename: ")
                saveBoard(saveName, board)
                print ()
            else:
                print ("Unknown choice!")
        except KeyboardInterrupt:
            print ("KeyboardInterrupt detected exiting\n")
            print ("Program ending.")
            sys.exit(0)
        except ValueError:
            print ("Please input an integer")
        except Exception as e:
            print (e)
    board.clear()   
    print ("Program ending.")     
    return None

if __name__ == "__main__":
    main()