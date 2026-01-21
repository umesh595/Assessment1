import re
emails = ["test@gmail.com", "hello@abc", "user@yahoo.com", "admin@site.org"]
def solve(emails):
    pattern="[\w_.]+@[\w_.]+\.com$"
    for email in emails:
        if re.match(pattern,email):
            yield email
print(list(solve(emails)))
class Payment:
    def __init__(self,amount):
        self.__amount=amount
    def pay(self):
        raise NotImplementedError("this was not implemented")
class CreditCardPayment(Payment):
    def pay(self):
        return "fmethod1 with amount {self.__amount}"
    def process_payment(self,payment_obj):
        if isinstance(self.__payment_obj,)
        
class UPIPayment(Payment):
    def pay(self,method):
        return "fmethod2 with amount {self.__amount}"
p=Payment(1000)
print(p.pay())