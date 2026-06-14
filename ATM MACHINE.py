def check_balance(balance):
    print(f"YOUR CURRENT BALANCE IS: RUPEES{balance}")
     
def withdraw(balance, amount):
    if amount> balance:
        print("INSUFFICIENT BALANCE")
    else:
        balance = balance - amount
        print(f"WITHDRAW SUCCESSFUL & NEw BALANCE IS: RUPEES{balance}")
        return balance

def deposite(balance, amount):
    balance = balance + amount
    print(f"DEPOSITE SUCCESSFUL & NEw BALANCE IS: RUPEES{balance}")
    return balance

def atm():
    balance = 10000
    print("🏦 WELCOME TO THE ATM 🏦")

    while True:
         print("\n CHOOSE OPTION")
         print("1. CHECK BALANCE")
         print("2. WITHDRAW MONEY")
         print("3. DEPOSITE MONEY")
         print("4. CHECK EXIT")
         choice = input("ENTER YOUR CHOICE: ")

         if choice == "1":
             check_balance(balance)
         elif choice == "2":
            amount = float(input("ENTER AMOUNT TO WITHDRAW: "))
            balance = withdraw(balance, amount)
         elif choice == "3":
             amount = float(input("ENTER AMOUNT TO DEPOSITE: "))
             balance = deposite(balance, amount)
         elif  choice == "4":
             print("EXIT, GOODBYE")
         else:
             print("INVALID CHOICE")

atm()

    