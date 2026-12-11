from getpass import getpass
from pwdlib import PasswordHash
from src.database.connection import SessionLocal
from src.database.models import User


password_hash = PasswordHash.recommended()

username = input("Enter admin username: ").strip()
email = input("Enter admin email: ").strip().lower()

password = getpass("Enter admin password: ")
confirmed_password = getpass("Confirm admin password: ")

if password != confirmed_password:
    raise ValueError("Passwords do not match.")

if not username or not email or not password:
    raise ValueError("All fields are required.")

hashed_password = password_hash.hash(password)

with SessionLocal() as db:  
    existing_user = db.query(User).filter((User.username == username) | (User.email == email)).first()

    if existing_user:
        raise ValueError("A user with this username or email already exists.")

    admin = User(
        username=username,
        email=email,
        password_hash=hashed_password,
        role="admin"
    )

    db.add(admin)
    db.commit()
    db.refresh(admin)

    print("\nAdministration account created successfully.")
    print("user id:", admin.id)
    print("username:", admin.username)
    print("email:", admin.email)
    print("role:", admin.role)