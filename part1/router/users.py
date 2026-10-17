from fastapi import APIRouter, HTTPException, status
from models.users import (
    User,
    UserUpdate,
    GetUsersResponse,
    CreateUserResponse,
    DeleteUserResponse,
    UpdateUserResponse
)

router = APIRouter()

usuarios: list[User] = [
    User(id=1, name="juan perez"),
    User(id=2, name="pepe sanchez"),
]


@router.get("/user")
def get_users() -> GetUsersResponse:
    r = GetUsersResponse(users=usuarios)
    return r

@router.get("/user/active")
def get_active_users() -> GetUsersResponse:
    return GetUsersResponse(users=[user for user in usuarios if user.is_active])

@router.get("/user/inactive")
def get_inactive_users() -> GetUsersResponse:
    return GetUsersResponse(users=[user for user in usuarios if not user.is_active])

@router.delete("/user/{id}")
def delete_user(id: int) -> DeleteUserResponse:
    for user in usuarios:
        if user.id == id:
            usuarios.remove(user)
            return DeleteUserResponse(message="ususario borrado")

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Usuario no encontrado"
    )


@router.post("/user")
def create_user(user: User) -> CreateUserResponse:
    usuarios.append(user)
    return CreateUserResponse(message="usuario creado")


@router.put("/user/{id}")
def update_user(id: int, user: UserUpdate) -> UpdateUserResponse:
    for usuario in usuarios:
        if usuario.id == id:
            if user.name is not None:
                usuario.name = user.name
            if user.is_active is not None:
                usuario.is_active = user.is_active
            return UpdateUserResponse(user=usuario)

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Usuario no encontrado"
    )
    