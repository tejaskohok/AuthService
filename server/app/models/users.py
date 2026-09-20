
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# In production these come from your database, never from a dictionary
users_db = {
    "john": {"username": "john", "hashed_password": pwd_context.hash("secret123"), "role": "user"},
    "admin": {"username": "admin", "hashed_password": pwd_context.hash("supersecret"), "role": "admin"},
}
