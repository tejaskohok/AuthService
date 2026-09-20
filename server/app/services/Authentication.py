from passlib.context import CryptContext

from server.app.repository.user import get_user
from server.app.schemas.auth import AuthenticationType

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class Authentication:

    def __init__(self, auth_type: AuthenticationType, credentials: dict):
        self.__auth_type = auth_type
        self.__credentials = credentials


    def authenticate(self):
        if self.__auth_type == AuthenticationType.SESSION:
            return self.__authenticate_with_session()
        elif self.__auth_type == AuthenticationType.JWT:
            return self.__authenticate_with_jwt()
        elif self.__auth_type == AuthenticationType.OIDC:
            return self.__authenticate_with_oidc()

    def __authenticate_with_session(self):
        # Authenticate user with session
        print("Authenticating with session...")
        username = self.__credentials.get('username')
        user = get_user(username)
        if not user:
            print (f"User with username '{username}' not found.")
            return False  # Return False if user is not found

        password = self.__credentials.get('password')
        if not pwd_context.verify(password, user.get('hashed_password')):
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
        return True  # Return True if authentication is successful  

