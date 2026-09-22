
from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware

from authServer.app.services.security import SECRETE_KEY

from .router.auth import router as auth_router

app = FastAPI()


app.add_middleware(
    SessionMiddleware,
    secret_key=SECRETE_KEY,
    https_only=True,
    same_site="lax",
    max_age=3600,  # Session expiration time in seconds (1 hour)
)


app.include_router(auth_router)
