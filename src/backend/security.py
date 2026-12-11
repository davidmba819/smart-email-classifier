from pwdlib import PasswordHash

# Initialize the password hasher 
password_hash = PasswordHash.recommended()

# Function to hash a password
def hash_password(password: str) -> str:
    """
    Hashes a password using the configured password hasher.
    
    Args:
        password (str): The plain text password to hash.
        
    Returns:
        str: The hashed password.
    """
    return password_hash.hash(password)

# Function to verify a password against a hashed password
def verify_password(password: str, hashed_password: str) -> bool:
    """
    Verifies a password against a hashed password.
    
    Args:
        password (str): The plain text password to verify.
        hashed_password (str): The hashed password to compare against.
        
    Returns:
        bool: True if the password matches the hash, False otherwise.
    """
    return password_hash.verify(password, hashed_password)