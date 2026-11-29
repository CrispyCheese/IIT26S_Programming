from datetime import datetime

MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")
WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

def readTimestamps(Pfilename:str, PdateList:list[datetime])->None:
    """Function that reads a file, filters out empty lines and adds dates in lines to datetime list"""
    file = open(Pfilename, 'r', encoding="UTF-8")
    data = file.readlines()
    for i in range(len(data)):
        line = data[i].rstrip()             #Removing newline characters
        if (len(line) == 0):
            continue
        else:
            stamp = datetime.fromisoformat(line)
            PdateList.append(stamp)
    file.close()
    data.clear()
    return None

def calcYears(PYear:int, PTimestamps:list[datetime])->int:
    yearCount = 0
    for i in range(len(PTimestamps)):
        if (PYear == PTimestamps[i].year):
            yearCount += 1
    return yearCount

def calcMonths(PMonth:str, PTimestamps:list[datetime])->int:
    monthCount = 0
    if (PMonth.strip().capitalize() in MONTHS):
        index = MONTHS.index(PMonth.capitalize()) + 1
        for i in range(len(PTimestamps)):
            if (index == PTimestamps[i].month):
                monthCount += 1
    else:
        print ("Incorrect month input")
    return monthCount

def calceWeekdays(PWeekday:str, PTimestamps:list[datetime])->int:
    dayCount = 0
    correctFormat = PWeekday.strip().capitalize()
    if (correctFormat in WEEKDAYS):
            index = WEEKDAYS.index(correctFormat)
            for i in range(len(PTimestamps)):
                if (index == PTimestamps[i].weekday()):
                    dayCount += 1
    else:
        print ("Incorrect day input")
    return dayCount