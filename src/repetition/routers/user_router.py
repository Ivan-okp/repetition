from fastapi import APIRouter, Form, HTTPException, status, Depends
from typing import Annotated

from pydantic import EmailStr
from sqlalchemy.ext.asyncio import AsyncSession

from repetition.models.user_model import UserModel
from repetition.repositories.user_repository import UserRepository
from repetition.schemas.user_schemas import CreateUser, UserView
from repetition.validators.all_validate import Validator
from repetition.database_core.database import db_helper

router = APIRouter(
    prefix="/users",
    tags=["Пользователи"],
)

@router.get(
    "/user",
    response_model=list[UserView],
)
async def get_user(
        session: AsyncSession = Depends(
            db_helper.session_dependency
        )
):
    users = await UserRepository.get_all_users(
        session=session
    )
    return users

@router.get(
    "/user/{user_id}",
    response_model=UserView,
)
async def get_specific_user(
        user_id: int,
        session: AsyncSession = Depends(
            db_helper.session_dependency
        )
):
    specific_user = await UserRepository.get_user(
        session= session,
        user_id=user_id
    )
    if specific_user is not None:
        return specific_user

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="User not found"
    )

@router.post(
    "/create_user",
    response_model=UserView,
)
async def create_new_user(
        first_name: Annotated[str, Form(...)],
        last_name: Annotated[str, Form(...)],
        email: Annotated[EmailStr, Form(...)],
        password: Annotated[str, Form(...)],
        session: AsyncSession = Depends(
            db_helper.session_dependency
        )
) -> UserModel:
    new_user = CreateUser(
        first_name=first_name,
        last_name=last_name,
        email=Validator.email_validator(email),
        password=Validator.password_validator(password)
    )
    created_user = await UserRepository.create_user(
        session= session,
        new_user=new_user,
    )
    if created_user is not None:
        return created_user

    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Invalid request",
    )

async def update_user(
        user_id: str,

        session: AsyncSession = Depends(...),
):
    ...