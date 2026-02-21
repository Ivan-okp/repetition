from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.engine import Result

from repetition.models.user_model import UserModel
from repetition.schemas.user_schemas import CreateUser, UserView, UpdateUser


class UserRepository:

    @classmethod
    async def get_all_users(
            cls,
            session: AsyncSession
    ) -> list[UserModel | None]:
        stmt = select(UserModel).order_by(UserModel.id)
        result: Result = await session.execute(stmt)
        users = result.scalars().all()
        return list(users)

    @classmethod
    async def get_user(
            cls,
            session: AsyncSession,
            user_id,
    ) -> UserModel | None:
        specific_user = await session.get(UserModel, user_id)
        return specific_user

    @classmethod
    async def create_user(
            cls,
            session: AsyncSession,
            new_user: CreateUser,
    ) -> UserModel:
        user_dict = new_user.model_dump()
        user_for_create = UserModel(**user_dict)
        session.add(user_for_create)
        await session.commit()
        await session.refresh(user_for_create)
        return user_for_create

    @classmethod
    async def update_user(
            cls,
            session: AsyncSession,
            user: UserModel,
            user_update: UpdateUser,
    ):
        for key, value in user_update.model_dump().items():
            setattr(user, key, value)
        await session.commit()
        return user

    @classmethod
    async def update_user_partial(
            cls,
            session: AsyncSession,
            user: UserModel,
            user_update: UpdateUser,
    ):
        user_update.model_dump(ex\\)