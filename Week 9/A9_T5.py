########################################################
# Task A9_T5
# Developer Juuso Reunamo
# Date 2026-12-06
########################################################
import sys

def main():
    print ("Program starting.")
    rgb = ("red", "green", "blue")
    values:list[int] = [0, 0, 0]    #List for the rgb values
    for i in range(len(rgb)):       #Loop through red, green and blue
        try:
            value = int(input(f"Insert {rgb[i]}: "))
            if (0 <= value <= 255):
                values[i] = value     
            else:
                raise Exception(f"Value {value} is out of range 0-255.")    #Error if user inputs invalid rgb values
        except ValueError:
            print (f"Invalid input for {rgb[i]}. Please enter an integer.")
        except Exception as e:
            print (e)
        finally:            #Print out the final error message, cleanup and exit the program
            print ("Couldn't perform the designed task due to the invalid input values.")
            print ("Program ending.")
            values.clear()
            sys.exit(0)
    print (f"RGB details:\n- Red {values[0]}\n- Green {values[1]}\n- Blue {values[2]}")
    print (f"Hex #{values[0]:02x}{values[1]:02x}{values[2]:02x}")       #Print the hexcode of the rgb
    values.clear()
    print ("Program ending.")
    return None

if __name__ == "__main__":
    main() 