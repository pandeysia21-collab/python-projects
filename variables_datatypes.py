name=input("ENTER YOUR NAME:")
day=input("ENTER DAY:")

Lucky_number=ord(name[0]) + ord(name[-1]) +  int(day)
print(Lucky_number)