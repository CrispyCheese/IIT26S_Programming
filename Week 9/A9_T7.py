########################################################
# Task A9_T7
# Developer Juuso Reunamo
# Date 2026-12-06
########################################################
import sys
import os

def copyFile(Psource:str, Pdestination:str):
    print (f"Copying file \"{Psource}\" to \"{Pdestination}\".")
    with open(Psource, "r", encoding="utf-8") as file:
            content = file.readlines()
    contCopying = True
    if (os.path.exists(Pdestination)):              #Check if destination file already exists
        contCopying = False
        print (f"Destination file \"{Pdestination}\" already exists.")
        while True:                                 #Loop until user confirms or denies file overwrite
            yesOrNo = input("Do you want to overwrite it? (y/n): ")
            if (yesOrNo.lower() == "y"):
                contCopying = True
                break
            elif (yesOrNo.lower() == "n"):
                break
            else:
                print ("Unknown choice!")
    if (contCopying):
        with open(Pdestination, "w", encoding="utf-8") as destFile:
            destFile.writelines(content)
    content.clear()
    return None

def showHelp():
    print ("Invalid amount of arguments.")
    print (f"[USAGE] python A9_T7.py source_Filename destination_Filename")

def main():
    print ("Program starting.")
    try:
        if (len(sys.argv) == 3):
            sourceFile = sys.argv[1]
            destFile = sys.argv[2]
            print (f"Source file \"{sourceFile}\"\nDestination file \"{destFile}\"")
            copyFile(sourceFile, destFile)
        else:
            
            showHelp()
    except FileNotFoundError:
        print (f"Couldn't copy \"{sourceFile}\" to \"{destFile}\".")
        sys.exit(-1)
    print ("Program ending.")
    return None

if __name__ == "__main__":
    main()