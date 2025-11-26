from typing import Annotated

from pydantic import UUID4, ConfigDict, Field

from workout_api.contrib.schemas import BaseSchema


class TrainingCenterIn(BaseSchema):
    name: Annotated[
        str,
        Field(
            description="Training Center Name",
            example="CT Joaquim Grava",
            max_length=20,
        ),
    ]
    address: Annotated[
        str,
        Field(
            description="Training Center Address",
            example="Rua São Jorge",
            max_length=60,
        ),
    ]
    owner: Annotated[
        str,
        Field(
            description="Training Center Owner",
            example="Corinthians",
            max_length=30,
        ),
    ]


class TrainingCenterAthlete(BaseSchema):
    name: Annotated[
        str,
        Field(
            description="Training Center Name",
            example="CT Joaquim Grava",
            max_length=20,
        ),
    ]


class TrainingCenterOut(TrainingCenterIn):
    model_config = ConfigDict(from_attributes=True)

    id: Annotated[UUID4, Field(description="Training Center ID")]
