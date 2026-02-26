import json,os,time

file = "database.json"

with open (file,'r') as file:
    content = json.load(file)

def save_to_database():
    with open ('database.json','w') as file:
        json.dump(content,file)

class Banking:

    def __init__(self, username:str, password:int):
        self.username = username
        if self.username in content and password == content[self.username]:
            self.MAIN()
        else:
            print('not found')

    def MAIN(self):
        options ={"balance":self.balance,"withdrawal":self.withdrawal,"deposit":self.deposit,"exit":self.exit}
        for num,option in enumerate(options):
            print(f"{num}){option}")
        while True:
            user_input = input("option:")
            if user_input in options:
                time.sleep(1)
                os.system('clear')
                options[user_input]()
                break



    def balance(self):
        print(f"current balance ${content["checking"]}")
    def withdrawal(self):
        self.balance()
        while True:
            amount = int(input("withdrawal amount $"))
            if amount > content["checking"]:
                print("not enough funds.")
            else:
                content["checking"] = content["checking"] - amount 
                save_to_database()
                break
    def deposit(self):
        self.balance()
        amount = int(input("desposit amount $"))
        content["checking"] = content["checking"] + amount 
        save_to_database()
    def exit(self):
        exit()

keys = []
for key in content:
    keys.append(key)

print(f"username = {keys[0]}")
username = input('username:')
print(f"password = {content[keys[0]]}")
password = int(input('password:'))
Banking(username,password)