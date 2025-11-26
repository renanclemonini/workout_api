from typing import TYPE_CHECKING

from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from workout_api.contrib.models import BaseModel

if TYPE_CHECKING:
    from workout_api.athletes.models import AthleteModel


class TrainingCenterModel(BaseModel):
    __tablename__ = "training_centers"

    pk_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )
    name: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        unique=True,
    )
    address: Mapped[str] = mapped_column(
        String(60),
        nullable=False,
    )
    owner: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
    )

    athletes: Mapped[list["AthleteModel"]] = relationship(
        "AthleteModel", back_populates="training_center"
    )
