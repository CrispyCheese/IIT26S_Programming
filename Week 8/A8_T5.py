import loginLib
from template import showOptions, askChoice

def main():
    print ("Program starting.")
    while True:
        showOptions("Login,Register")
        userChoice = askChoice("Your choice", 2)
        if (userChoice == 0):
            print ("Exiting program.\n")
            break
        elif (userChoice < 0 or userChoice > 2):
            print (f"Unknown choice \"{userChoice}\"!\n")
            continue
        elif (userChoice == 1):
            name = input("Insert username: ")
            password = input("Insert password: ")
            login = loginLib.login(name, password)
            if (login == True):
                print ("Authentication successful!\n")
                while True:
                    showOptions("View profile,Change password")
                    loggedInChoice = askChoice("Your choice", 2)
                    if (loggedInChoice == 0):
                        print ("Logging out\n")
                        break
                    elif (loggedInChoice < 0 or loggedInChoice > 2):
                        print (f"Unknown choice \"{loggedInChoice}\"!\n")
                    elif (loggedInChoice == 1):
                        profile = loginLib.viewProfile(name)
                        print (f"Profile ID {profile[0]} - {profile[1]}\n")
                    elif (loggedInChoice == 2):
                        newPW = input("Insert new password: ")
                        loginLib.change_password(name, newPW)
                        print ("Password changed!\n")
            else:
                print ("Authentication failed!\n")
        elif (userChoice == 2):
            newUser = (input("Insert username: "))
            newUserPW = (input("Insert password: "))
            loginLib.register(newUser, newUserPW)
            print ("User registration completed!\n")
    print ("Program ending.")
    return None

if __name__ == "__main__":
    main() 