from typing import Annotated
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from annotated_types import MinLen, MaxLen


class BaseUser(BaseModel):
    first_name: str = Field(..., min_length=2, max_length=30)
    last_name: Annotated[str, MinLen(2), MaxLen(30)]
    email: EmailStr = Field(..., min_length=5, max_length=30)
    password: Annotated[str, MinLen(9)]


class CreateUser(BaseUser):
    pass

class UpdateUser(BaseUser):
    pass


class UserView(BaseUser):
    model_config = ConfigDict(from_attributes=True)

    id: int
