import jwt
from pwdlib import PasswordHash

from authServer.app.config import get_settings

SECRETE_KEY = get_settings().secret_key
ALGORITHM = get_settings().algorithm
EXPIRE_MINUTES = get_settings().access_token_expire_minutes

password_hash = PasswordHash.recommended()

# password_hash = PasswordHash((
#     Argon2Hasher(),  # New hashes will use Argon2
#     BcryptHasher(),  # Legacy bcrypt hashes can still be verified
# ))

hash_text = lambda text: password_hash.hash(text)

verify_hash = lambda first_hash, second_hash: password_hash.verify(first_hash, second_hash)

DUMMY_HASH = hash_text("dummypassword")


def encode_token(to_encode):
    return jwt.encode(to_encode, SECRETE_KEY, algorithm=ALGORITHM)

def decode_token(to_decode):
    try:
        return jwt.decode(to_decode, key=SECRETE_KEY, algorithms=[ALGORITHM])
    except jwt.ExpiredSignatureError:
        print("The token has expired.")
    except jwt.InvalidTokenError:
        print("The token is invalid.")