# patterm: : Strategy (the main one), Factory, Decorator, Observer

# O: Open Closed Principle

# Meaning: code should be open for extension but closed for modification.

# Problem: If we want to add new functionality, 
# we should not modify existing code.
# Instead, we should extend it.

# Add a payment method and choose which payment method to use at runtime.

from typing import Protocol
from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter()


class PaymentMethod(Protocol):
    def pay(self, amount: float) -> None:
        ...
        
class StripePayment:
    def pay(self, amount: float) -> None:
        print(f"Paying {amount} using Stripe")

class PaypalPayment:
    def pay(self, amount: float) -> None:
        print(f"Paying {amount} using Paypal")
        
# If you want you can add more payment methods
# without modifying existing code.

payment_methods: dict[str, PaymentMethod] = {
    "stripe": StripePayment(),
    "paypal": PaypalPayment()
}

class PaymentInput(BaseModel):
    method: str = Field(..., description="Payment method to use")
    amount: float = Field(..., gt=0, description="Amount to pay")

@router.post("/pay/{method}/{amount}")
def pay(method: str, amount: float):
    if method not in payment_methods:
        return {"error": "Payment method not supported"}
    payment_methods[method].pay(amount)
    return {"message": f"Paid {amount} using {method}"}