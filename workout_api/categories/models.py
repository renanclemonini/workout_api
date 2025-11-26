from typing import TYPE_CHECKING

from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from workout_api.contrib.models import BaseModel

if TYPE_CHECKING:
    from workout_api.athletes.models import AthleteModel


class CategorieModel(BaseModel):
    __tablename__ = "categories"

    pk_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )
    name: Mapped[str] = mapped_column(
        String(10),
        nullable=False,
        unique=True,
    )

    athletes: Mapped[list["AthleteModel"]] = relationship(
        "AthleteModel", back_populates="categorie"  # 👈 string literal
    )
