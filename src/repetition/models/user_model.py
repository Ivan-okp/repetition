from sqlalchemy.orm import Mapped

from repetition.models.base_model import Base


class UserModel(Base):
    __tablename__ = "user"

    first_name: Mapped[str]
    last_name: Mapped[str]
    email: Mapped[str]
    password: Mapped[str]