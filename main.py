from abc import ABC, abstractmethod
from typing import List


class Order:
    def __init__(self, items: List[str], amount: float):
        self.items = items
        self.amount = amount


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: float) -> None:
        pass


class CreditCardPayment(PaymentMethod):
    def pay(self, amount: float) -> None:
        print(f"{amount} paid with your credit card")


class PayPalPayment(PaymentMethod):
    def pay(self, amount: float) -> None:
        print(f"{amount} paid with your PayPal account")

class Notifier(ABC):
    @abstractmethod
    def send(self, message: str) -> None:
        pass


class EmailNotifier(Notifier):
    def send (self, message: str) -> None:  
        print (f"Email was sent: {message}")


class SMSNotifier(Notifier):
    def send (self, message: str) -> None:  
         print(f"SMS was sent: {message}")


class OrderService:
    def __init__(
        self,
        payment_method: PaymentMethod,
        notifier: Notifier
    ):

        self.payment_method = payment_method
        self.notifier = notifier

    def process_order(self, order: Order) -> None:
        self.payment_method.pay(order.amount)
        self.notifier.send("Your order has been successfully processed.")

order = Order(items=["Apple", "Banan", "Mango"],amount= 100)

payment_method = CreditCardPayment()

notifier = SMSNotifier()

order_service = OrderService(payment_method=payment_method,notifier=notifier)

order_service.process_order(order)


