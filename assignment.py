def shutDown(x):
    if x.lower() == "yes":
        return "Shutting down"
    elif x.lower()== "no":
        return "Shut down aborted"
    else:
        return "Invalid input" 
x= input("Enter whether you want to shut you device down: ")
print(shutDown(x))