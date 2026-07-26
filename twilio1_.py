from twilio.rest import Client
class InvalidAccountError(Exception):
    def _init_(self,message=("Invalid account operation")):
        self.message=message
        super()._init_(self.message)
    
class BankAccount:
    def _init_(self,account_number,balance,phone_number):
        self.account_number=account_number
        self.balance=balance
        self.phone_number=phone_number

        self.account_sid=''
        self.auth_token=''
        self.twillio_number=''

        self.cleint=client(self.account_sid,self.auth_token)
    
    def send_sms(self,message):
        self.client.message.create(
            body=message,
            from_=self.twollio_number,
            to=self.phone_number
        )

    def withdraw(self,amount):
        try:
            if amount>self.balance:
                raise InvalidAccountError("insuffecient funds for withdraw")
            self.balance-=amount
            msg=f"withdraw of ₹(amount:.2f)sucessfull.available balance:${self.balance:.2f}"
            self.send_sms(msg)
            return self.balance
        except InvalidAccountError as e:
            self.send_sms(str(e))

    def deposit(self,amount):
        try:
            if amount<0:
                raise InvalidAccountError("deposit amount must be positive")
            self.balance+=amount
            msg=f"withdraw of ₹(amount:.2f)sucessfull.available balance:${self.balance:.2f}"
            self.send_sms(msg)
            return self.balance
        except InvalidAccountError as e:
            self.send_sms(str(e))
try:
    account=BankAccount=("U0998XXXXXX",10000,"+91")

    try:
        withdraw_amount=float(input("Enter amount to withdraw(₹):"))
        amount.withdraw(withdraw_amount)
    except InvalidAccountError as e:
        print(f"custom exception caught:{e}")
    finally:
        print("withdraw amount completed")

    try:
        deposit_amount=float(input("Enter amount to deposit(₹):"))
        amount.deposit(deposit_amount)
    except InvalidAccountError as e:
        print(f"custom exception caught:{e}")
    finally:
        print("deposit attempt completed")

except Exception as e:
    print(f"unexpected error:{e}")