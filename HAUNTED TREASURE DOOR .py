import random
print("\033[92m WELCOME TO  THE HAUNTED DOOR TREASURE \033[0m")
print("YOU'RE IN A ROOM WITH 3 DOORS ONE WILLL HELP YOU TO ESCAPE AND OTHERS MAY TRAP YOU")

correct_door = random.randint(1,3)
choice = int(input("ENTER NUMBER FROM (1-3): "))
 
if correct_door == choice:
    print("\033[93m CONGRATS! YOU CHOOSE CORRECT DOOR]")
elif choice == 1 or choice == 2 or choice == 3:
    print("\033[91m SORRY! YOU ARE TRAP")
else:
    print("INVALID CHOICE")

print("\033[93m COMPUTER CHOICE",correct_door)


 

