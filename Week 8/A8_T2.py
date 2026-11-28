import mathLib
from template import showOptions, askChoice, chckFloatInput

def main()->None:
    print ("Program starting.")
    value1 = 0
    value2 = 0
    while True:
        showOptions("Add,Subtract,Multiply,Divide")
        calcChoice = askChoice("Your choice", 4)
        if (calcChoice == 0):
            print ("Exiting program\n")
            break
        elif (0 >= calcChoice or  calcChoice >= 4):
            print (f"Unknown choice \"{calcChoice}\"!")
        elif (calcChoice == 1):
            value1 = chckFloatInput("Insert first to be summed value: ")
            value2 = chckFloatInput("Insert second to be summed value: ")
            result = mathLib.add(value1, value2)
            print (f"{value1} + {value2} = {result:.8f}")
        elif (calcChoice == 2):
            value1 = chckFloatInput("Insert value to be subtracted from: ")
            value2 = chckFloatInput("Insert value to subtract:")
            result = mathLib.subtract(value1, value2)
            print (f"{value1} - {value2} = {result:.8f}")
        elif (calcChoice == 3):
            value1 = chckFloatInput("Insert value to be multiplied: ")
            value2 = chckFloatInput("Insert value for multiplier: ")
            result = mathLib.multiply(value1, value2)
            print (f"{value1} * {value2} = {result:.8f}")
        elif (calcChoice == 4):
            value1 = chckFloatInput("Insert value to be divided: ")
            value2 = chckFloatInput("Insert value of the divider: ")
            result = mathLib.divide(value1, value2)
            print (f"{value1} / {value2} = {result:.8f}")
    print ("Program ending.")
    return None

if __name__ == "__main__":
    main() 