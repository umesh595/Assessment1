class Payment:
    def __init__(self,amount):
        self._amount=amount
    def pay(self):
        raise NotImplementedError("this shouldnt be implemented")
class CreditCardPayment(Payment):
    def pay(self):
        return f"method1 with amount {self._amount}"
class UPIPayment(Payment):
    def pay(self):
        return f"method2 with amount {self._amount}"
def process_payment(payment_obj):
    return payment_obj.pay()
c=CreditCardPayment(500)
u=UPIPayment(500)
print(process_payment(c))
print(process_payment(u))