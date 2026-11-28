from svgwrite import Drawing
import svgDrawLib
from template import showOptions, askChoice, chckIntInput
import math
    
def calcHexagonPoints()->list[tuple]:
    """Function that calculates point coordinates for a hexagon to be drawn using svg Polygon"""
    points:list[tuple] = []                                             #List to contain the point coordinates
    centerX = chckIntInput("- Middle point X: ")
    centerY = chckIntInput("- Middle point Y: ")
    apothem = chckIntInput("- Apothem length: ")
    circumRadius = apothem / math.cos(math.radians(30))                 #Radius of the circle touching the points
    for i in range(6):                                                  #Loop through to get coordinates
        angle = math.radians(60 * i)                                    #Hegagon with a face horizontal add 30 to the value to get point up
        pointX = centerX + (circumRadius * math.cos(angle))             #X coordinate of the point
        pointY = centerY + (circumRadius * math.sin(angle))             #Y coordinate of the point
        points.append((round(pointX), round(pointY)))
    return points

def main():
    drwng = Drawing()
    print ("Program starting.")
    while True:
        showOptions("Draw square,Draw circle,Draw hexagon,Save svg")
        userChoice = askChoice("Your choice", 4)
        if (userChoice == 0):
            print ("Exiting...\n")
            break
        elif (userChoice < 0 or userChoice > 4):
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
        elif (userChoice == 3):         #Draw hexagon
            print ("Insert hexagon details:")  
            points = calcHexagonPoints()
            fillColor = input("Insert fill: ")
            strokeColor = input("Insert stroke: ")
            svgDrawLib.drawHxgn(drwng, points, fillColor, strokeColor)
            print ()
        elif (userChoice == 4):         #Save svg 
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