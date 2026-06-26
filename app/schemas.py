from enum import Enum

from pydantic import BaseModel, Field


class Role(str, Enum):
    admin = "admin"
    editor = "editor"
    viewer = "viewer"


class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=6)
    role: Role = Role.viewer


class UserPublic(BaseModel):
    username: str
    role: Role


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"