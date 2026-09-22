from enum import Enum

from pydantic import BaseModel, ConfigDict, Field, field_validator


class Role(int, Enum):

    USER = 1
    ADMIN = 2

class UserModel(BaseModel):

    username: str=Field(min_length=3, max_length=50) 
    password: str=Field(min_length=6, max_length=100)
    role: Role=Field(default=Role.USER)

class AuthenticationType(int, Enum):

    SESSION = 1
    JWT = 2
    OIDC = 3

class LoginForm(BaseModel):
    model_config = ConfigDict(use_enum_values=True) # Converts Enums to raw values on dump

    username: str=Field(min_length=3, max_length=50)
    password: str=Field(min_length=6)
    auth_type: AuthenticationType

    @field_validator("password")
    @classmethod
    def validate_password(cls, password: str):
        if not password.isalnum():
            raise ValueError("Password must contain at least one special character.",)
        return password


