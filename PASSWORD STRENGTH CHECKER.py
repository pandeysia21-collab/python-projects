while True:
    password =  input("ENTER PASSWORD: ")
    length = len(password) >=8
    upper = any( char.isupper() for char in password)
    digit = any( char.isdigit() for char in password)
    special = any( char in "@#$%&*/" for char in password)

    if length and upper and digit and special:
        print("\033[92m STRONG PASSWORD\033[0m")
    elif length and(upper or digit or special):
        print("\033[93m MODERATE PASSWORD\033[0m")
    else:
        print("\033[91m WEAK PASSWORD\033[0m")