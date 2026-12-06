########################################################
# Task A10_T5
# Developer Juuso Reunamo
# Date 2026-12-06
########################################################
import sys

def recursiveFactorial(Pnum:int)->int:
    if (Pnum == 0):         #It has reached the final recursion step
        return 1            #Start by returning 1 up the chain of recursive functions
    return Pnum * recursiveFactorial(Pnum - 1)

def main():
    print ("Program starting.")
    try:
        if (len(sys.argv) < 2):
            number = int(input("Insert factorial: "))
        else:
            number = int(sys.argv[1])
            print (f"Factorial \'{number}\' was passed via CLI.")
        if (number < 0):
            raise Exception(f"Number {number} is less than 0 unable to to calculate factorial.")
        print (f"Factorial {number}!")
        if (number > 1):                #Printing out the multiplication sequence in one row
            print ("1", end="")             
            for i in range(2, number + 1):
                print (f"*{i}", end="")
        else:
            print (f"{number} * {number}", end="")  #If number is 1 or 0
        print (" = " + str(recursiveFactorial(number)))
    except ValueError:
        print(f"Invalid input \'{number}\' cannot be converted to integer")
    except RecursionError:
        print ("Stack overflow due to too large input number")
    except Exception as e:
        print (e)
    print ("Program ending.")
    return None

if __name__ == "__main__":
    main()