def readValueFile(Pfilename:str, Pcontent:list[int]):
    with open(Pfilename, "r", encoding="utf-8") as file:
        for line in file:
            try:
                if (len(line.strip()) > 0):
                    Pcontent.append(int(line.rstrip()))
            except ValueError:
                print (f"line \"{line}\" in \"{Pfilename}\" is not convertible to integer skipping")
                continue
    return None