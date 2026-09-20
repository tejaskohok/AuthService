
from fastapi import FastAPI, Path, Query
from starlette.middleware.sessions import SessionMiddleware

from .config import get_settings
from .router.auth import router as auth_router

app = FastAPI()


app.add_middleware(
    SessionMiddleware,
    secret_key=get_settings().secret_key,
    https_only=True,
    same_site="lax",
)


app.include_router(auth_router)

