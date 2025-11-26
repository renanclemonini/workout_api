from typing import Optional
from uuid import UUID, uuid4

from fastapi import APIRouter, Body, HTTPException, Query, status
from sqlalchemy import select

from workout_api.categories.models import CategorieModel
from workout_api.categories.schemas import CategorieIn, CategorieOut
from workout_api.categories.services import (
    create_new_categorie,
    delete_categorie,
    get_all_categories,
    get_categorie_by_id,
    update_categorie,
)
from workout_api.contrib.dependencies import DataBaseDependencie

router = APIRouter()


@router.post(
    "/",
    summary="Create New Categorie",
    status_code=status.HTTP_201_CREATED,
    response_model=CategorieOut,
)
async def post(
    db_session: DataBaseDependencie,
    categorie_in: CategorieIn = Body(...),
) -> CategorieOut:
    return await create_new_categorie(
        db_session=db_session,
        categorie_in=categorie_in,
    )


@router.get(
    "/",
    summary="Retrieve Categories List",
    status_code=status.HTTP_200_OK,
    response_model=list[CategorieOut],
)
async def get(
    db_session: DataBaseDependencie,
    name: Optional[str] = Query(None, description="Filter by Name"),
    limit: int = Query(10, ge=1, le=100, description="Quantity Per Page"),
    offset: int = Query(0, ge=0, description="Records to skip"),
) -> list[CategorieOut]:
    categories: list[CategorieOut] = await get_all_categories(
        db_session=db_session,
        name=name,
        limit=limit,
        offset=offset,
    )

    return categories


@router.get(
    "/{id}",
    summary="Retrieve Categorie By ID",
    status_code=status.HTTP_200_OK,
    response_model=CategorieOut,
)
async def get_by_id(
    categorie_id: UUID, db_session: DataBaseDependencie
) -> CategorieOut:
    categorie: CategorieModel = await get_categorie_by_id(
        categorie_id=categorie_id,
        db_session=db_session,
    )

    return CategorieOut.model_validate(categorie)


@router.patch(
    "/{id}",
    summary="Update Categorie",
    response_model=CategorieOut,
    status_code=status.HTTP_200_OK,
)
async def update_categorie_by_id(
    db_session: DataBaseDependencie,
    categorie_id: UUID,
    categorie_in: CategorieOut = Body(...),
) -> CategorieOut:
    return await update_categorie(
        db_session=db_session,
        categorie_id=categorie_id,
        categorie_up=categorie_in,
    )


@router.delete(
    "/{id}",
    summary="Delete Categorie",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_categorie_by_id(
    db_session: DataBaseDependencie,
    categorie_id: UUID,
) -> None:
    await delete_categorie(db_session=db_session, categorie_id=categorie_id)
