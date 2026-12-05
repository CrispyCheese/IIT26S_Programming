########################################################
# Task A9_T4
# Developer Juuso Reunamo
# Date 2026-12-06
########################################################
TEMP_MIN = -273.15
TEMP_MAX = 10000

def collectCelsius():
        feed = float(input("Insert Celsius: "))
        if (TEMP_MIN <= feed <= TEMP_MAX):
            return feed
        else:
            raise Exception(f"{feed} temperature out of range.")

def main():
    print ("Program starting.")
    try:
        temp = collectCelsius()
        print (f"You inserted {temp} °C")
    except ValueError as e:
         print (e)
    except Exception as e:
         print (e)
    return None

if __name__ == "__main__":
    main() 