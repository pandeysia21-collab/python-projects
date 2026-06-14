print("\033[93m WELCOME TO ZODIAC BASED PREEDICTION \033[0m \n ")

name = input("WHAT IS YOUR NAME : ")
zodiac = input("ENTER YOUR ZODIAC : ")

print(f"\033[91m{name}! here is your fortune:\033[0m")

if zodiac.lower() == "aries":
    print("COMPLETE LONG PENDING TASk")
elif zodiac.lower() == "taurus":
    print("PATIENCE WILL BRING SUCCESS")
elif zodiac.lower() == "gemini":
    print("AN INTERESTING CONVERSION WILL HAPPEN")
else:
    print("NOT ABLE TO RECOGNISE YOUR ZODIAC")
