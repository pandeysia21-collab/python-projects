contact = {}

while True:
    print("\n ------CONTACT MANGEMENT------")
    print("1. ADD CONTACT ")
    print("2. UPDATE CONTACT ")
    print("3. REMOVE CONTACT ")
    print("4. SEARCH CONTACT ")
    print("5. DISPLAY ALL CONTACT ")
    print("6. EXIT ")

    choice = input("ENTER YOUR CHOICE: ")


    if choice == "1":
        name = input(" ENTER YOUR NAME: ")
        number = input(" ENTER YOUR NUMBER: ")
        contact[name] = number
        print(f"CONTACT {name} ADDED  SUCCESSFULLY")

    elif choice == "2":
        name = input(" ENTER CONTACT NAME TO UPDATE: ")
        if name in contact:
            number = input(" ENTER NEW NUMBER: ")
            print(f"CONTACT {name} UPDATED SUCCESSFULLY")
        else:
            print(f"CONTACT {name} NOT FOUND")

    elif choice == "3":
         name = input(" ENTER CONTACT NAME TO REMOVE: ")
         if name in contact:
             del contact[name]
             print(f"CONTACT {name} REMOVED SUCCESSFULLY")
         else:
              print(f"CONTACT {name} NOT FOUND")

    elif choice == "4":
        name = input(" ENTER CONTACT NAME TO SEARCH: ")
        if name in contact:
            print(f"{name} NUMBER IS {contact[name]}")
        else:
             print(f"CONTACT {name} NOT FOUND")

    elif choice == "5":
        if contact:
            print("\n ALL CONTACT: ")
            for name, number in contact.items():
                print(f"{name} : {number}")
        else:
            print("NO CONTACT AVAILABLE")

    elif choice == "6":
        print("GOODBYE, BYE")
        break

    else:
        print("INVALID CHOICE,PLEASE CHOOSE VALID CHOICE")

             
         

        
    


