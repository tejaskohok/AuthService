from authServer.app.models.users import users_db


def get_user(username: str) -> dict | None:
    user = users_db.get(username)
    if user:
        return user
    return None