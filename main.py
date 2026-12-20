from pathlib import Path
import os

def createfile():
    try:
        name = input("Please enter you file name:- ")
        path = Path(name)
        if not path.exists():
            with open(path, "w") as file:
                data = input("You can write in you file now:-\n")
                file.write(data)
            print("File created successfully!")
        else:
            print("Error! file name already exists!")
    except Exception as err:
        print(f" An error occured as {err}")

def readfile():
    try:
        name = input("Please enter you file name:- ")
        path = Path(name)
        if path.exists():
            with open(path, "r") as file:
                content = file.read
                print(f"Your file content is:-\n {content}")
        else:
            print("Error, no such file exists!")       
    except Exception as err:
        print(f"An error occured as {err}") 

def updatefile():
    try:
        name = input("Please enter you file name:- ")
        path = Path(name)
        if path.exists():
            print("Operations:-")
            print("1. Renaming the file")
            print("2. Appending the file")
            print("3. Overwriting the file")

            choice = int(input("Choose from the following options:- "))

            if choice == 1:
                new_name = input("Enter the new name of your file:- ")
                new_path = Path(new_name)
                if not new_path.exists():
                    path.rename(new_path)
                    print("Renamed successfully!")
                else:
                    print("File name already exists!")

            elif choice == 2:
                with open(path,"a") as file:
                    data = input("Enter what you want to append:-\n")
                    file.write("\n" + data)
                print("Content successfully appended!")
            
            elif choice == 3:
                with open(path, "w") as file:
                    data = input("Enter anything you want to overwrite:-\n")
                    file.write("\n"+ data)
                print("Content successfully overwritten!")
            else:
                print("Sorry, Please choose a valid input!")   
    except Exception as err:
        print(f"An error occured as {err}")
           
def deletefile():
    try:
        name = input("Please Enter your file name:- ")
        path = Path(name)
        if path.exists():
            path.unlink()
            print("File deleted successfully!")
        else:
            print("Error, no such file exists!")
    except Exception as err:
        print(f"An exception occured as {err}")


print("Press 1 for creating a file")
print("Press 2 for reading a file")
print("Press 3 for updating a file")
print("Press 4 for deleting a file")

user = int(input("\nchoose from following options:- "))

if user == 1:
    createfile()
elif user == 2:
    readfile()
elif user == 3:
    updatefile()
elif user == 4:
    deletefile() 
else:
    print("Sorry, Please choose the valid option.")    

