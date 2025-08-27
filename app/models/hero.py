from . import Base, TimestampMixin, intpk, favorite_heroes_table
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer
from sqlalchemy.ext.mutable import MutableList
from sqlalchemy.types import JSON
from ..utils.crud import CRUDMixin
from sqlalchemy import Enum as SqlEnum
from ..utils.constant_data import Dota_2_Hero_Attributes, Dota_2_Hero_Factions


class HeroModel(Base, TimestampMixin, CRUDMixin):
    __tablename__ = "hero"

    id: Mapped[intpk] = mapped_column(init=False)

    localized_name: Mapped[str] = mapped_column(String(100))  # e.g. "Anti-Mage"

    primary_attr: Mapped[Dota_2_Hero_Attributes] = mapped_column(
        SqlEnum(Dota_2_Hero_Attributes, name="dota2_hero_attributes_enum"),
        nullable=False,
    )

    faction: Mapped[Dota_2_Hero_Factions] = mapped_column(
        SqlEnum(Dota_2_Hero_Factions, name="dota2_hero_factions_enum"), nullable=False
    )

    attack_type: Mapped[str] = mapped_column(String(10))  # "Melee" or "Ranged"

    roles: Mapped[list[str]] = mapped_column(MutableList.as_mutable(JSON))

    connections: Mapped[list["HeroModel"]] = relationship("HeroModel")

    favorited_by_profiles: Mapped[list["ProfileModel"]] = relationship(
        "ProfileModel",
        secondary=favorite_heroes_table,
        back_populates="favorite_heroes",
    )
