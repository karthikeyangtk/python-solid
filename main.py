from fastapi import FastAPI

from python_solid.single_responsibility import router as order_router
from python_solid.open_closed import router as payment_router
from python_solid.liskov_substitution import router as liskov_router
from python_solid.interface_segregation import router as interface_router
from python_solid.dependency_inversion import router as dependency_router

app = FastAPI(title="SOLID Principles API", version="1.0.0")

app.include_router(
    order_router,
    prefix="/orders",
    tags=["Single Responsibility Principle"],
)
app.include_router(payment_router, prefix="/payments", tags=["Open Closed Principle"])
app.include_router(liskov_router, prefix="/liskov", tags=["Liskov Substitution Principle"])
app.include_router(interface_router, prefix="/interface", tags=["Interface Segregation Principle"])
app.include_router(dependency_router, prefix="/dependency", tags=["Dependency Inversion Principle"])