########################################################
# Task A9_T6
# Developer Juuso Reunamo
# Date 2026-12-06
########################################################
import sys

def writeLines(Plines:list[str]):
    filename = input("Insert filename:")
    file = open(filename, "w", encoding="utf-8")
    file.writelines(Plines)
    file.close()
    print (f"{len(Plines)} saved to \"{filename}\"\n")
    return None

def showOptions():
    print ("Options:")
    print ("1 - Insert line\n2 - Save lines\n0 - Exit")
    return None

def main():
    print ("Program starting.")
    lines:list[str] = []        #List for containing user inputs
    try:
        while True:
            showOptions()
            try:
                choice = int(input("Your choice: "))
                if (choice == 0):
                    print ("Exiting program.")
                    break
                elif (choice == 1):
                    line = input("Insert line: ") + "\n"        
                    lines.append(line)
                    print ()
                elif (choice == 2):
                    if (len(lines) == 0):
                        print ("Nothing to save.\n")
                    else:
                        writeLines(lines)  
                else:
                    print ("Unknown choice! Input a number between 0-2.\n")
            except ValueError:
                print ("Invalid choice! Please input an integer between 0-2.\n")
                continue
    
    except KeyboardInterrupt:
        if (len(lines) > 0):
            print ("Keyboard interrupt and unsaved progress!")
        else:
            print ("Closing suddenly")
    finally:
        if (len(lines) > 0):                            #If user has unsaved lines
            yesNo = input("Save before quit(y/n)?: ")
            if (yesNo.lower() == "y"):
                writeLines(lines)         
        lines.clear()                                   #Cleanup
        print ("Program ending.")
        sys.exit(0)
        
    lines.clear()
    print ("Program ending.")
    return None

if __name__ == "__main__":
    main() 