from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, Float, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from workout_api.contrib.models import BaseModel

if TYPE_CHECKING:
    from workout_api.categories.models import CategorieModel
    from workout_api.training_center.models import TrainingCenterModel


class AthleteModel(BaseModel):
    __tablename__ = "athletes"

    pk_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )
    name: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )
    cpf: Mapped[str] = mapped_column(
        String(11),
        nullable=False,
        unique=True,
    )
    age: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )
    weight: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )
    height: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )
    genre: Mapped[str] = mapped_column(
        String(1),
        nullable=False,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
    )

    # Relacionamentos usando strings
    categorie: Mapped["CategorieModel"] = relationship(
        "CategorieModel",
        back_populates="athletes", 
        lazy='selectin'
    )
    categorie_id: Mapped[int] = mapped_column(ForeignKey("categories.pk_id"))

    training_center: Mapped["TrainingCenterModel"] = relationship(
        "TrainingCenterModel",  
        back_populates="athletes",
        lazy='selectin' 
    )
    training_center_id: Mapped[int] = mapped_column(
        ForeignKey("training_centers.pk_id")
    )
