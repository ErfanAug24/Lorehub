from . import Base, intpk, TimestampMixin
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import Optional
from ..utils.crud import CRUDMixin


class UserModel(Base, TimestampMixin, CRUDMixin):
    __tablename__ = "user_account"
    id: Mapped[intpk] = mapped_column(init=False)
    username: Mapped[str] = mapped_column(String(80), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    fullname: Mapped[Optional[str]] = mapped_column(String(120))
    revoked_tokens: Mapped[list["RevokedTokenModel"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )
    passwords: Mapped[list["UserPasswordModel"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )
    likes: Mapped[list["LikeModel"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )
    account = relationship(
        "AccountModel",
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan",
    )
