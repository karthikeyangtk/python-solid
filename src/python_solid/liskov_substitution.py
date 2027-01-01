# Pattern: Strategy, Template Method,
# Adapter (each works only if every implementation keeps the same promise)
# We don't have a absract class,
# but we have a contract that every implementation should follow.

# Intention or meaning: Derived classes must be substitutable for their base classes.
# If a class is derived from another class,
# it should be able to replace the base class without affecting the correctness of the program.

# if code works with a parent type, it must also work with any child type, without surprises.

# Problem: If we have a payment method class, and we want to add a new payment method,
# but for COD we won't refund the money, but for other payment methods we will refund the money.

from fastapi import APIRouter
from abc import ABC, abstractmethod

router = APIRouter()

class Payment(ABC):
    @abstractmethod
    def pay(amount: float) -> None:
        pass
    
class RefundablePayment(Payment):
    @abstractmethod
    def refund(amount: float) -> None:
        pass
    
class OnlinePayment(RefundablePayment):
    def pay(self, amount: float) -> None:
        print(f"Paying {amount} using Online Payment")
        
    def refund(self, amount: float) -> None:
        print(f"Refunding {amount} using Online Payment")
        
class CODPayment(Payment):
    def pay(self, amount: float) -> None:
        print(f"Paying {amount} using COD Payment")
        
methods: dict[str, Payment] = {
    "online": OnlinePayment(),
    "cod": CODPayment()
}

@router.post("/pay/{method}/{amount}")
def pay(method: str, amount: float):
    if method not in methods:
        return {"error": "Payment method not supported"}
    methods[method].pay(amount)
    return {"message": f"Paid {amount} using {method}"}

@router.post("/refund/{method}/{amount}")
def refund(method: str, amount: float):
    pay_method = methods.get(method)
    if pay_method is None:
        return {"error": "Payment method not supported"}
    if not isinstance(pay_method, RefundablePayment):
        return {"error": "Payment method is not refundable"}
    pay_method.refund(amount)
    return {"message": f"Refunded {amount} using {method}"}
