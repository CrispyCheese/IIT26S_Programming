########################################################
# Task A9_T1
# Developer Juuso Reunamo
# Date 2026-12-05
########################################################

def main():
    print ("Program starting.\n")
    total = 0
    while True:
        feed = input("Insert a floating-point value(0 to stop): ")
        try:
            if (float(feed) == 0):
                break
            else:
                total += float(feed)
        except ValueError:
            print(f"Error! \'{feed}\' couldn't be converted to float.")
    print (f"\nFinal sum is {total:.2f}")
    print ("Program ending.")
    return None

if __name__ == "__main__":
    main() 