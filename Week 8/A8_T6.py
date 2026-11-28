from svgwrite import Drawing
import svgDrawLib
from template import showOptions, askChoice, chckIntInput

def main():
    drwng = Drawing()
    print ("Program starting.")
    while True:
        showOptions("Draw square,Draw circle,Save svg")
        userChoice = askChoice("Your choice", 3)
        if (userChoice == 0):
            print ("Exiting...\n")
            break
        elif (userChoice < 0 or userChoice > 3):
            print (f"Unknown choice \"{userChoice}\"!\n")
        elif (userChoice == 1):         #Draw square
            print ("Insert square details")
            sqrX = chckIntInput("- Left edge position: ")
            sqrY = chckIntInput("- Top edge position: ")
            sideLength = chckIntInput("- Side length: ")
            sqrFill = input("- Fill color: ")
            sqrOutline = (input("- Stroke color: "))
            svgDrawLib.drawSqr(drwng, (sqrX, sqrY), (sideLength, sideLength), sqrFill, sqrOutline)
            print ()
        elif (userChoice == 2):         #Draw circle
            print ("Insert circle details:")
            centX = chckIntInput("- Center X coord: ")
            centY = chckIntInput("- Center Y coord: ")
            rad = chckIntInput("- Radius: ")
            circleFill = input("- Fill color: ")
            circleOutline = input("- Stroke color: ")
            svgDrawLib.drawCrcl(drwng, (centX, centY), rad, circleFill, circleOutline)
            print()
        elif (userChoice == 3):         #Save svg 
            name = input("Insert filename: ")
            print (f"Saving file to\"{name}\"")
            while True:
                char = input("Proceed (y/n)?: ")                #Verify if user wants to save
                if (char.lower() == "y"):
                    svgDrawLib.saveSvg(drwng, name)
                    print ("Vector saved successfully!\n")
                    break
                elif (char.lower() == "n"):
                    print ("Aborting save operation.")
                    break
                else:
                    print ("Incorrect input")        
    print ("Program ending.")

if __name__ == "__main__":
    main() 