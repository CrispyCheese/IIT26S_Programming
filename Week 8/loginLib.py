from hashlib import md5 
CREDENTIALS_FILE = "credentials.txt"
DELIMITER = ";"

def register(Pusername:str, Ppassword:str):
    file = open(CREDENTIALS_FILE, "a+", encoding="utf-8")
    file.seek(0)
    users = file.readlines()
    file.write(f"{len(users)};{Pusername};{md5(bytes(Ppassword, encoding="utf-8")).hexdigest()}\n")
    file.close()
    users.clear()
    return None

def viewProfile(Pusername:str)->list[str]:
    file = open(CREDENTIALS_FILE, "r", encoding="utf-8")
    profiles = file.readlines()
    for i in range(len(profiles)):
        chckProfile = profiles[i]
        if (Pusername in chckProfile):
            userProfile = chckProfile.split(";")
            break
    file.close()
    profiles.clear()
    return userProfile

def login(Pusername, Ppassword)->bool:
    file = open(CREDENTIALS_FILE, "r", encoding="utf-8")
    users = file.readlines()
    pwHashed = md5(bytes(Ppassword, encoding="utf-8")).hexdigest()
    valid = bool()
    for i in range(len(users)):
        profile = users[i].strip().split(";")
        if (Pusername == profile[1]):
            if (pwHashed == profile[2]):
                valid = True
                break
            else:
                valid = False
                break
    file.close()
    users.clear()
    return valid

def change_password(Pusername, Ppassword):
    file = open(CREDENTIALS_FILE, "r+", encoding="utf-8")
    profiles = file.readlines()
    newPW = md5(bytes(Ppassword, encoding="utf-8")).hexdigest()
    for i in range(len(profiles)):
        user = profiles[i].split(";")
        if (user[1] == Pusername):
            user[2] = newPW + "\n"
            profiles[int(user[0])] = ";".join(user)
            break
    file.seek(0)
    file.writelines(profiles)
    file.close()
    profiles.clear()
    return None