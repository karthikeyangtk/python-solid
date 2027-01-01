# Pattern: Repository, Facade, service layer

# Intention or meaning: Class have only one reason to change,
# it should have only one responsibility.

# Problem: Consider you put all your business logic in one class, 
# it will be hard to maintain and test.
# If you have multiple responsibilities in a single class,
# it will be hard to change one responsibility without affecting the others.

from fastapi import APIRouter
from pydantic import BaseModel, EmailStr, Field

router = APIRouter()

class Item(BaseModel):
    price: float = Field(gt=0)
    quantity: int = Field(gt=0)
    
class Order(BaseModel):
    items: list[Item] = Field(min_length=1)
    email: EmailStr
    
class CalculatePrice:
    def __init__(self, order: Order):
        self.order = order
        
    def calculate_order_price(self) -> float:
        total_price = sum(i.price * i.quantity for i in self.order.items)
        return total_price

class EmailService:
    def __init__(self, smtp):
        self.smtp = smtp
        
    def send_email(self, email: EmailStr, total: float) -> None:
        print(f"Sending email through {self.smtp} to {email} with total price: {total}")

class OrderRepository:
    def __init__(self, db):
        self.db = db
    
    def save_order(self, order: Order) -> None:
        # self.db.save(order)
        print(f"Order saved to database: {order}")
        
class OrderService:
    def __init__(self, db: OrderRepository, email_service: EmailService):
        self.db, self.email_service = db, email_service

    def place_order(self, order: Order) -> float:
        # Calculate total price
        calculator = CalculatePrice(order)
        total_price = calculator.calculate_order_price()
        
        # Save order to database
        self.db.save_order(order)
                
        # Send email
        self.email_service.send_email(order.email, total_price)
        return total_price
    

@router.post("/place_order")
def create_order(order: Order):
    # Simulate a database connection
    db = OrderRepository(db="Database Connection")
    
    # Simulate an email service
    email_service = EmailService(smtp="smtp.example.com")
    
    order_service = OrderService(db, email_service)
    total_price = order_service.place_order(order)
    
    return {"message": "Order placed successfully", "total_price": total_price}