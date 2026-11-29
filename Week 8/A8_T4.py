import datestampLib
from datetime import datetime
from template import showOptions, askChoice, chckIntInput

def main():
    stampList:list[datetime] = []
    print ("Program starting.")
    filename = input("Insert filename: ")
    datestampLib.readTimestamps(filename, stampList)
    while True:
        showOptions("Calculate amount of timestamps during year,Calculate amount of timestamps during month,Calculate amount of timestamps during weekday")
        userChoice = askChoice("Your choice", 3)
        if (userChoice == 0):
            print ("Exiting program.\n")
            break
        elif (userChoice < 0 or userChoice > 3):
            print (f"Unknown choice \"{userChoice}\"!\n")
            continue
        elif (userChoice == 1):
            year = chckIntInput("Insert year: ")
            yearCount = datestampLib.calcYears(year, stampList)
            print (f"Amount of timestamps containing year \'{year}\' is {yearCount}\n")
        elif (userChoice == 2):
            month = input("Insert month: ")
            monthCount = datestampLib.calcMonths(month, stampList)
            print (f"Amount of timestamps containing month \'{month}\' is {monthCount}\n")
        elif (userChoice == 3):
            day = input("Insert weekday: ")
            dayCount = datestampLib.calceWeekdays(day, stampList)
            print (f"Amount of timestamps containing day \'{day}\' is {dayCount}\n")
    print ("Program ending.")

if __name__ == "__main__":
    main() 