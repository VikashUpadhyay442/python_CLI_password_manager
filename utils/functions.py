from colorama import Fore,init
init(autoreset=True)

ERROR=Fore.RED
INFO=Fore.CYAN
PROMPT=Fore.MAGENTA
OTHER=Fore.BLUE

def menu():
    while True:
        print(f"{INFO}The Code for following operations are:")
        print(f"{INFO}Add a new password: 1")
        print(f"{INFO}Search password: 2")
        print(f"{INFO}Update the password: 3")
        print(f"{INFO}Delete the password: 4")
        print(f"{INFO}List all services name: 5")
        print(f"{INFO}Total count of your passwords: 6")
        print(f"{INFO}Exit: 7\n")

        try:
            code=int(input(f"{PROMPT}What would you like to do: ").strip())
            if not 1<=code <=7:
                raise ValueError
        except ValueError:
            print(f"{ERROR}[ERROR]: Please enter correct code.")
            wait()
        else:
            return code
        
def services():
    while True:
        try:
            service=input(f"{PROMPT}What is the name of the service: ").strip().lower()
            if len(service)<1:
                raise ValueError
        except ValueError:
            print(f"{ERROR}[ERROR]: Please write the service name.")
        else:
            return service

def usernames():
    while True:
        try:
            username=input(f"{PROMPT}What is the username: ").strip()
            if len(username)<1:
                raise ValueError
        except ValueError:
            print(f"{ERROR}[ERROR]: Please write the username.")
        else:
            return username

def passwords():
    while True:
        try:
            password=input(f"{PROMPT}What is the password: ").strip()
            if len(password)<8:
                raise ValueError
        except ValueError:
            print(f"{ERROR}[ERROR]: Please keep the password 8 character or above.")
        else:
            return password

def wait():
    input(f"{OTHER}[MENU]: Please press Enter to go back to main menu...")
