from .json import *

from colorama import Fore,init
init(autoreset=True)

SUCCESS=Fore.GREEN
ERROR=Fore.RED
INFO=Fore.CYAN
PROMPT=Fore.MAGENTA
TABLE=Fore.YELLOW
OTHER=Fore.BLUE
WARNING=Fore.YELLOW

TABLE_WIDTH=30

class Manager():

    def __init__(self):
        self.key=24
        self.path="passwords.json"
        self.dictionary=load_json(self.path)
    
    def exist(self,service):
        if service in self.dictionary:
            return True
        else:
            return False

    def add(self, service:str, username, password):
        if self.exist(service):
            print(f"{ERROR}[ERROR]: The service already exits in password manager.")
            print(f"{INFO}If you want to update it please choose option 3.")
            return
        encrypted_password=self.encryption(password)
        self.dictionary[service]={"service":service.title(),
                                  "username":username,
                                  "password":encrypted_password,}
        dump_json(self.path,self.dictionary)
        print(f"{SUCCESS}[SUCCESS]: New password added.")
    
    def search(self,service):
        if not self.exist(service):
            print(f"{ERROR}[ERROR]: You do not have any password saved for {service}")
            print(f"{INFO}Please create a password with option 1.")
            return
        data=self.dictionary[service]
        decrypted_password=self.encryption(data["password"])
        print(f"{TABLE}| {'SERVICE':<{TABLE_WIDTH}} | {'USERNAME':<{TABLE_WIDTH}} | {'PASSWORD':<{TABLE_WIDTH}} |")
        print(f"{TABLE}{"-"*(TABLE_WIDTH*3 +10)}")
        print(f"{TABLE}| {data["service"]:<{TABLE_WIDTH}} | {data["username"]:<{TABLE_WIDTH}} | {decrypted_password:<{TABLE_WIDTH}} |")
    
    def update(self,service,username,password):
        if not self.exist(service):
            print(f"{ERROR}[ERROR]: You do not have a password for {service}")
            print(f"{INFO}If you want to create a password please choose option 1.")
            return
        encrypted_password=self.encryption(password)
        new_dictionary={"username":username,
                        "password":encrypted_password}
        self.dictionary[service].update(new_dictionary)
        dump_json(self.path,self.dictionary)
        print(f"{SUCCESS}[SUCCESS]: Password updated.")
        
    def delete(self,service):
        if not self.exist(service):
            print(f"{ERROR}[ERROR]You do not have a password for {service}")
            return
        delete=input(f"{ERROR}[WARNING] ARE YOU SURE YOU WANT TO DELETE {service.title()}. THIS ACTION IS IRREVERSIBLE.(Y/N): \n").strip().lower()
        if delete=="y":
            del self.dictionary[service]
            dump_json(self.path,self.dictionary)
            print(f"{SUCCESS}[SUCCESS]: Password has been deleted.")
        else:
            print(f"{WARNING}Operation cancelled by user.")
    
    def count(self):
        return len(self.dictionary)
    
    def services(self):
        return [i.get("service") for i in self.dictionary.values()]

    def encryption(self,password):
        return "".join(chr(ord(i)^self.key) for i in password)
    