########################################################
# Task A9_T2
# Developer Juuso Reunamo
# Date 2026-12-06
########################################################
import sys

def main():
    print ("Program starting.")
    try:
        number = int(input("Insert exit code(0-255): "))
    except ValueError:
        print ("Error! Input an integer. Defaulting to 1.")
        number = 1
    try:
        sys.exit(number)
    except SystemExit as e:
        if (e.code == 0):
            print ("Clean exit")
        else:
            print ("Error code")
        raise
    print ("Program ending.")
    return None

if __name__ == "__main__":
    main() 