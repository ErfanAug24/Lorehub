from sqlalchemy.orm import DeclarativeBase, MappedAsDataclass
from sqlalchemy import MetaData, String, Table, Column
from typing_extensions import Annotated
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime, timezone


class Base(DeclarativeBase, MappedAsDataclass):
    metadata = MetaData(
        naming_convention={
            "ix": "ix_%(column_0_label)s",
            "uq": "uq_%(table_name)s_%(column_0_name)s",
            "ck": "ck_%(table_name)s_%(constraint_name)s",
            "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
            "pk": "pk_%(table_name)s",
        }
    )


intpk = Annotated[int, mapped_column(primary_key=True)]
str30 = Annotated[str, mapped_column(String(30))]
user_fk = Annotated[int, mapped_column(ForeignKey("user_account.id"))]


favorite_heroes_table = Table(
    "favorite_heroes",
    Base.metadata,
    Column("profile_id", ForeignKey("profile.id"), primary_key=True),
    Column("hero_id", ForeignKey("hero.id"), primary_key=True),
)

favorite_stories_table = Table(
    "favorite_stories",
    Base.metadata,
    Column("profile_id", ForeignKey("profile.id"), primary_key=True),
    Column("story_id", ForeignKey("story.id"), primary_key=True),
)


class TimestampMixin:
    __abstract__ = True
    created: Mapped[datetime] = mapped_column(
        default=lambda: datetime.now(timezone.utc), init=False
    )
    updated: Mapped[datetime] = mapped_column(
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        init=False,
    )
