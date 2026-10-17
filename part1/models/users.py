from pydantic import BaseModel
from typing import List


class UserBase(BaseModel):
    name: str
    is_active: bool = True


class User(UserBase):
    id: int


class UserUpdate(BaseModel):
    name: str | None = None
    is_active: bool | None = None


class GetUsersResponse(BaseModel):
    users: List[User]


class CreateUserResponse(BaseModel):
    message: str


class DeleteUserResponse(BaseModel):
    message: str


class UpdateUserResponse(BaseModel):
    user: User