from src.config import settings
from sqlalchemy import text
from src.database.connection import SessionLocal, engine
from src.database.models import User


with SessionLocal() as db:

    # Create a new user
    user = User(
        username="test_user",
        email="testuser@example.com",
        password_hash="hashed_password"
    )

    db.add(user)
    db.commit()

    # Retrieve the user
    db.refresh(user)

    print("Created user:")
    print("ID:", user.id)
    print("Username:", user.username)
    print("Role:", user.role)
    print("Active:", user.is_active)

    # Retrieve the user using its primary key
    retrieve_user = db.get(User, user.id)

    print("\nRetrieved user:")
    print(retrieve_user.username)

    # Remove the user
    db.delete(retrieve_user)
    db.commit()

    print("\nUser deleted successfully.")






