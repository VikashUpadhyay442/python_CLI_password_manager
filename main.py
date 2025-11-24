from utils import functions
from utils.manager import Manager
from colorama import Fore,init
init(autoreset=True)

SUCCESS=Fore.GREEN
INFO=Fore.CYAN
TABLE=Fore.YELLOW
OTHER=Fore.BLUE

TABLE_WIDTH=30

def main():
    manager=Manager()
    print(f"{OTHER}Welcome to CLI Password Manager.")
    while True:
        code=functions.menu()
        if code==1:
            print(f"{INFO}You are trying to add a new password.")
            print(f"{INFO}Please fill out the details: ")
            manager.add(functions.services(),functions.usernames(),functions.passwords())
            functions.wait()
        elif code ==2:
            print(f"{INFO}You choose to search for password. Please enter service name.")
            manager.search(functions.services())
            functions.wait()
        elif code==3:
            print(f"{INFO}You choose to update the password. \nPlease enter service name and new username and password.")
            manager.update(functions.services(),functions.usernames(),functions.passwords())
            functions.wait()
        elif code==4:
            print(f"{INFO}You choose to delete the password. Please enter service name.")
            service=functions.services()
            manager.delete(service) 
            functions.wait()
        elif code==5:
            print(f"{INFO}All the services you have saved are: ")
            print(f"{TABLE}\n| {'SERVICES':<{TABLE_WIDTH}} |")
            for i in manager.services():
                print(f"{TABLE}{"-"* (TABLE_WIDTH+4)}")
                print(f"{TABLE}| {i:<{TABLE_WIDTH}} |")
            print()
            functions.wait()
        elif code == 6:
            print(f"{INFO}Total number of passwords you saved are:")
            print(f"{SUCCESS}{manager.count()}")
            functions.wait()
        elif code==7:
            print(f"{OTHER}Exiting...")
            break





    
if __name__=="__main__":
    main()