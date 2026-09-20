from typing import Annotated

from fastapi import Form, Request, routing

from server.app.schemas.auth import LoginForm
from server.app.services.Authentication import Authentication

router = routing.APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login")
def authenticate_user(request: Request, login_data: Annotated[LoginForm, Form()]):
    """
    Authenticate a user based on the provided authentication type and credentials.
    """

    credentials = {'username': login_data.username, 'password': login_data.password}

    if request.session.get('user') == credentials.get('username'):
        return {"message": f"User '{credentials.get('username')}' is already logged in."}

    auth = Authentication(auth_type=login_data.auth_type, credentials=credentials)
    if auth.authenticate():
        request.session['user'] = credentials.get('username')
        return {"message": f"Authentication successful for user: {credentials.get('username')}"}
        
    else:
        return {"message": f"Authentication failed for user: {credentials.get('username')}"}


@router.post("/logout")
async def logout(request: Request):
    user = request.session.get("user")

    if user:
        print(f'Logging out user: {user}')
        request.session.clear()
        return {"message": "Logged out"}
    return {"message": "No user is currently logged in."}