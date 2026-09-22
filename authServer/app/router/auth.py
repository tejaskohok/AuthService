
from typing import Annotated

from fastapi import Cookie, Form, Request, Response, routing

from authServer.app.schemas.auth import AuthenticationType, LoginForm
from authServer.app.services.Authentication import Authentication
from authServer.app.services.security import EXPIRE_MINUTES, decode_token

router = routing.APIRouter(prefix="/auth", tags=["Authentication"])




@router.post("/login")
def authenticate_user(request: Request, login_data: Annotated[LoginForm, Form()], response: Response):
    """
    Authenticate a user based on the provided authentication type and credentials.
    """

    credentials = {'username': login_data.username, 'password': login_data.password}

    if request.session.get('user') == credentials.get('username'):
        return {"message": f"User '{credentials.get('username')}' is already logged in."}

    auth = Authentication(auth_type=login_data.auth_type, credentials=credentials)
    authenticated = auth.authenticate()
    if not authenticated:
        return {"message": f"Authentication failed for user: {credentials.get('username')}"}

    if login_data.auth_type == AuthenticationType.SESSION:
            request.session['user'] = credentials.get('username')
    elif login_data.auth_type == AuthenticationType.JWT:
            token =  authenticated # Authentication toekn is returned from the authenticate method
            response.set_cookie(key="access_key", value=token,
                                httponly=True, samesite="lax",
                                max_age=EXPIRE_MINUTES * 60)
    return {"message": f"Authentication successful for user: {credentials.get('username')}"}


@router.get("/validate")
async def validate_session(access_token: Annotated[str, Cookie()]):
    print("Token recieved for validation:", access_token)
    return {"message": "No valid session found."}


@router.post("/logout")
async def logout(request: Request, response: Response):
    user = request.session.get("user")
    if user:
        print(f'Logging out user: {user}')
        request.session.clear()
        print ("Session cleared...")
    elif request.cookies.get("access_key"):
        token = decode_token(request.cookies.get("access_key"))
        user = token.get("sub")
        print ("Deleting cookie...")
        response.delete_cookie(key="access_key")
    else:
        return {"message": "No user is currently logged in."}
    return {"message": f"Logged out user: {user}"}