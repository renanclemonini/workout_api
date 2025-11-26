from typing import Annotated

from pydantic import UUID4, ConfigDict, Field

from workout_api.contrib.schemas import BaseSchema


class CategorieIn(BaseSchema):
    name: Annotated[
        str,
        Field(
            description="Nome da Categoria",
            example="Peso Pena",
            max_length=10,
        ),
    ]


class CategorieOut(CategorieIn):
    model_config = ConfigDict(from_attributes=True)

    id: Annotated[UUID4, Field(description="Identificador")]
