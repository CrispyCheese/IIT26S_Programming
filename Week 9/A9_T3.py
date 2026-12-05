########################################################
# Task A9_T3
# Developer Juuso Reunamo
# Date 2026-12-06
########################################################

def main():
    print ("Program starting.")
    filename = input("Insert filename: ")
    try:
        file = open(filename, "r", encoding="utf-8")
        lines = file.readlines()
        print (f"## {filename} ##")
        for i in range(len(lines)):
            print (f"{lines[i].rstrip()}")
        print (f"## {filename} ##")
    except FileNotFoundError:
        print (f"Couldn't read file \"{filename}\".")
    print ("Program ending.")
    return None

if __name__ == "__main__":
    main() 