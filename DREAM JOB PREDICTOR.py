name = input("ENTER YOUR NAME: ")
month = input("ENTER YOUR BIRTH MONTH: ")

print("\033[93mYOUR DREAM JOB IS\033[0m")

if month.lower() == "january":
    print("AI ENGINEER")
elif month.lower() == "february":
    print("FASHION DESIGNER")
elif month.lower() == "march":
    print("GAME DEVELOPMENT")
elif month.lower() == "april":
    print("ARTIST")
elif month.lower() == "may":
    print("DOCTOR")
else:
    print("IAS OFFICER")

