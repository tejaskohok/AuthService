
from authServer.app.services.security import hash_text

# In production these come from your database, never from a dictionary
users_db = {
    "john": {"username": "john", "hashed_password": hash_text("secret123"), "role": "user"},
    "admin": {"username": "admin", "hashed_password": hash_text("supersecret"), "role": "admin"},
}
