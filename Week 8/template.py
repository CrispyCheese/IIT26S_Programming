MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")
WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

def showOptions(Poptions:str)->None:
    """Receives options in a string separated by ',' prints options out in order"""
    options = Poptions.split(",")
    print ("Options:")
    for i in range(len(options)):
        print (f"{i + 1} - {options[i]}")
    print ("0 - Exit")
    return None
    
def askChoice(Pprompt:str, PchoiceAmount:int)->int:
    """Asks user for their choice and verifies that input is an integer"""
    while True:
        try:
            num = int(input(f"{Pprompt}: "))
            break
        except ValueError:
            print (f"Unknown choice please input numbers 0-{PchoiceAmount}")
    return num

def chckIntInput(Pquestion:str)->int:
    """Function to get integer from user"""
    while True:
        try:
            feed = int(input(Pquestion))
            break
        except ValueError:
            print ("Input an integer!")
    return feed

def chckFloatInput(Pquestion:str)->float:
    """Function to get float from user"""
    while True:
        try:
            feed = float(input(Pquestion))
            break
        except ValueError:
            print ("Input a floating point number!")
    return feed

def readFloatNumbers(Pfilename:str, Pnumbers:list[float])->None:
    """Function that reads a file and adds all the numbers into the parameter list as floats"""
    file = open(Pfilename, 'r', encoding="UTF-8")
    data = file.readlines()
    for i in range(len(data)):
        line = data[i].rstrip()             #Removing newline characters
        if (len(line) == 0):
            continue
        else:
            try:
                Pnumbers.append(float(line))
            except ValueError:
                print (f"Non numbers in the line {i}, skipping {line}")
    file.close()
    data.clear()
    return None

def readIntNumbers(Pfilename:str, Pnumbers:list[int])->None:
    """Function that reads a file and adds all the numbers into the parameter list as integers"""
    file = open(Pfilename, 'r', encoding="UTF-8")
    data = file.readlines()
    for i in range(len(data)):
        line = data[i].rstrip()             #Removing newline characters
        if (len(line) == 0):
            continue
        else:
            try:
                Pnumbers.append(int(line))
            except ValueError:
                print (f"Non numbers in the line {i}, skipping {line}")
    file.close()
    data.clear()
    return None

def readLines(Pfilename:str, Pnumbers:list[str])->None:
    """Function that reads a file, filters out empty lines and adds the rest into the parameter list"""
    file = open(Pfilename, 'r', encoding="UTF-8")
    data = file.readlines()
    for i in range(len(data)):
        line = data[i].rstrip()             #Removing newline characters
        if (len(line) == 0):
            continue
        else:
            Pnumbers.append(line)
    file.close()
    data.clear()
    return None