# Pattern: Dependency Injection, Repository, Factory, Adapter

# Intention or meaning: High-level modules should not depend on low-level modules.
# Both should depend on abstractions.

# business logic should not depend directly on a database or a vendor SDK.
# Both should depend on a shared contract.

# Problem: Instaed of adding direct repository in repo
# you could not change to another db service


# easy to change the repo for testing like fake db

from typing import Protocol
from fastapi import APIRouter, Depends

router = APIRouter()

class UserRepository(Protocol):
    def get_user(self, user_id: int) -> dict:
        ...
        
class MongoUserRepository:
    def get_user(self, user_id: int) -> dict:
        # MongoDB logic to get user
        return {"user_id": user_id, "name": "Mongo User"}
 
 # you can change the repo if you want to add new repo
def get_user_repo() -> UserRepository:
    # Here you can switch between different implementations
    return MongoUserRepository()

@router.get("/users/{user_id}")
def get_user(user_id: int, user_repo: UserRepository = Depends(get_user_repo)):
    user = user_repo.get_user(user_id)
    return user