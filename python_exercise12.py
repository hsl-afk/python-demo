class BankAccount:
    def __init__(self,name,number,balance,pin):
        self.__name = name
        self.__number = number
        self.__balance = int(balance)
        self.__pin = int(pin)
        
    def __str__(self):
        return f"Account Holder Name: {self.__name} \nAccount Number: {self.__number} \nTotal Balance: {self.__balance}"
    
    def add_money(self, amount):
        self.__balance+=amount
    
    def remove_money(self, amount):
        self.__balance-= amount
        
    def check_pin(self):
        check = int(input("Enter the Account pin :"))
        if self.__pin == check:
            self.__str__()
            print("Authenticated.")
            return True
        else:
            print("wrong pin.")
            return False
        
    def deposit(self):
        amount = int(input("Enter the amount you wanna add: "))
        if amount<=0:
            print("Invalid amount")
        else:
            result = self.check_pin()
            if result:
                self.add_money(amount)
                print(f"{amount} rupees are successfully added to your account")
                print(f"Your new balance is {self.__balance}")
            else:
                print("Amount Deposit Failed.")
                
    def withdraw(self):
        amount = int(input("Enter the amount you wanna Withdraw: "))
        if amount<0:
            print("Invalid amount")
        else:
            if(amount>self.__balance):
                print("Your account don't have sufficient balance")
            else:    
                result = self.check_pin()
                if result:
                    self.remove_money(amount)
                    print(f"{amount} rupees are successfully Withdrawn from your account")
                    print(f"Your new balance is {self.__balance}")
                else:
                    print("Amount Withdraw Failed.")

b1 = BankAccount(name="Ram",number="12345", balance=10000, pin=3456)
print(b1)
# b1.check_pin()
# b1.deposit()
# b1.withdraw()