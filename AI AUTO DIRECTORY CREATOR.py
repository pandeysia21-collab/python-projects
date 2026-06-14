import os 
folders = ["data","models","scripts","notebook","output"]
project = input("ENTER AI PROJECT NAME: ")

for folder in folders:
    path = os.path.join(project, folder)
    os.makedirs(path, exist_ok = True)
    print(f"CREATED:{path}")  
