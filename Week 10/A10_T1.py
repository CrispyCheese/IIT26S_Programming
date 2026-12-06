########################################################
# Task A10_T1
# Developer Juuso Reunamo
# Date 2026-12-06
########################################################

def readFile(Pfilename:str, Pcontent:list[str]):
    with open(Pfilename, "r", encoding="utf-8") as file:
        for line in file:
            if (len(line.strip()) > 0):
                Pcontent.append(line.rstrip())
    return None

def showVertically(Pcontent:list[str]):
    print ("# --- Vertically --- #")
    for i in range(len(Pcontent)):
        print (Pcontent[i])
    print ("# --- Vertically --- #")
    return None

def showHorizontally(Pcontent:list[str]):
    print ("# --- Horizontally --- #")
    print (f"{", ".join(Pcontent)}")
    print ("# --- Horizontally --- #")

def main():
    data:list[str] = []
    print ("Program starting.")
    try:
        filename = input("Insert filename: ")
        readFile(filename, data)
        if (len(data) > 0):
            showVertically(data)
            showHorizontally(data)
    except FileNotFoundError:
        print (f"File {filename} not found.")
    data.clear()
    print ("Program ending.")
    return None

if __name__ == "__main__":
    main()