from datetime import datetime, timedelta, timezone

from authServer.app.repository.user import get_user
from authServer.app.schemas.auth import AuthenticationType
from authServer.app.services.security import (
    DUMMY_HASH,
    EXPIRE_MINUTES,
    encode_token,
    verify_hash,
)


class Authentication:

    def __init__(self, auth_type: AuthenticationType, credentials: dict):
        self.__auth_type = auth_type
        self.__credentials = credentials


    def authenticate(self):
        if self.__auth_type == AuthenticationType.SESSION:
            return self.__authenticate_user()
        elif self.__auth_type == AuthenticationType.JWT:
            return self.__authenticate_with_jwt()
        elif self.__auth_type == AuthenticationType.OIDC:
            return self.__authenticate_with_oidc()

    def __user_exists(self, username):
        user = get_user(username)
        return user

    def __create_access_token(self, data: dict, expires_in_mins: int=EXPIRE_MINUTES):
        to_encode = data.copy()
        expires = datetime.now(timezone.utc) + timedelta(minutes=expires_in_mins)
        to_encode.update({"exp": expires})
        print ("Creating access token")
        return encode_token(to_encode)

    def __authenticate_user(self):
        # Authenticate user with session
        print("Authenticating with session...")
        username = self.__credentials.get('username')
        user = self.__user_exists(username)

        if not user:
            '''This ensures the endpoint takes roughly the same amount of
               time to respond whether the username is valid or not, preventing
               timing attacks that could be used to enumerate existing usernames.
            '''
            verify_hash("plaintextpassword", DUMMY_HASH)
            print (f"User with username '{username}' not found.")
            return False  # Return False if user is not found

        password = self.__credentials.get('password')
        if not verify_hash(password, user.get('hashed_password')):
            print("Invalid password.")
            return False  # Return False if password is invalid

        return True  # Return True if authentication is successful

    def __authenticate_with_oidc(self):
        # Authenticate user with OIDC

        print("Authenticating with OIDC...")
        return True  # Return True if authentication is successful

    def __authenticate_with_jwt(self):
        # Authenticate user with JWT
        print("Authenticating with JWT...")

        if self.__authenticate_user():
            user = self.__user_exists(self.__credentials.get('username'))

            data = {"sub": user.get("username"), 'role': user.get("role")}
            return  self.__create_access_token(data)

        return False
