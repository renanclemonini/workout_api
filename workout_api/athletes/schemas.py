from typing import Annotated, Optional

from pydantic import ConfigDict, Field, PositiveFloat

from workout_api.categories.schemas import CategorieIn
from workout_api.contrib.schemas import BaseSchema, OutMixin
from workout_api.training_center.schemas import TrainingCenterAthlete


class AthleteIn(BaseSchema):
    name: Annotated[
        str,
        Field(
            description="Nome do Atleta",
            example="Joao",
            max_length=50,
        ),
    ]
    cpf: Annotated[
        str,
        Field(
            description="CPF do Atleta",
            example="74052024036",
            max_length=11,
        ),
    ]
    age: Annotated[
        int,
        Field(
            description="Idade do Atleta",
            example=32,
        ),
    ]
    weight: Annotated[
        PositiveFloat,
        Field(
            description="Peso do Atleta",
            example=80.5,
        ),
    ]
    height: Annotated[
        PositiveFloat,
        Field(
            description="Altura do Atleta",
            example=1.73,
        ),
    ]
    genre: Annotated[
        str,
        Field(
            description="Sexo do Atleta",
            example="M",
            max_length=1,
        ),
    ]
    categorie: Annotated[
        CategorieIn,
        Field(
            description="Categorie ID",
        ),
    ]
    training_center: Annotated[
        TrainingCenterAthlete,
        Field(
            description="Training Center ID",
        ),
    ]


class AthleteOut(AthleteIn, OutMixin):
    model_config = ConfigDict(from_attributes=True)


class AthleteUpdate(BaseSchema):
    name: Annotated[
        Optional[str],
        Field(
            None,
            description="Nome do Atleta",
            example="Joao",
            max_length=50,
        ),
    ]
    age: Annotated[
        Optional[int],
        Field(
            None,
            description="Idade do Atleta",
            example=32,
        ),
    ]
