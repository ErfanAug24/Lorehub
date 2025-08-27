from sqlalchemy import ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from ..utils.crud import CRUDMixin
from . import Base, TimestampMixin, intpk, favorite_heroes_table


class ProfileModel(Base, TimestampMixin, CRUDMixin):
    __tablename__ = "profile"
    id: Mapped[intpk] = mapped_column(init=False)
    account_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("account.id"), unique=True
    )
    # Favorite heroes and stories
    favorite_heroes: Mapped[list["HeroModel"]] = relationship(
        secondary=favorite_heroes_table, back_populates="favorited_by_profiles"
    )
    favorite_stories: Mapped[list["StoryModel"]] = relationship(
        secondary="favorite_stories", back_populates="favorited_by_profiles"
    )
    # Profile followers and followings
    Followers: Mapped[list["FollowModel"]] = relationship(
        foreign_keys="FollowModel.followed_id",
        back_populates="followed",
        cascade="all, delete-orphan",
        uselist=True,
    )

    Followings: Mapped[list["FollowModel"]] = relationship(
        foreign_keys="FollowModel.follower_id",
        back_populates="follower",
        cascade="all, delete-orphan",
        uselist=True,
    )
    # Profile information
    account: Mapped["AccountModel"] = relationship(back_populates="profile")
    # Recent activities
    stories: Mapped[list["StoryModel"]] = relationship(back_populates="story")
    comments: Mapped[list["CommentModel"]] = relationship(back_populates="comment")
