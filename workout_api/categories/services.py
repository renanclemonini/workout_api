from typing import Optional
from uuid import UUID, uuid4

from fastapi import Body, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from workout_api.categories.models import CategorieModel
from workout_api.categories.schemas import CategorieIn, CategorieOut
from workout_api.contrib.dependencies import DataBaseDependencie


async def create_new_categorie(
    db_session: DataBaseDependencie,
    categorie_in: CategorieIn = Body(...),
) -> CategorieOut:
    categorie_out = CategorieOut(id=uuid4(), **categorie_in.model_dump())
    categorie_model = CategorieModel(**categorie_out.model_dump())
    db_session.add(categorie_model)
    try:
        await db_session.commit()
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_303_SEE_OTHER,
            detail=f"There is already a categorie with that name: {categorie_in.name}",
        )

    return categorie_out


async def get_all_categories(
    db_session: DataBaseDependencie,
    name: Optional[str],
    limit: int = 0,
    offset: int = 0,
) -> list[CategorieOut]:
    query = select(CategorieModel)

    if name:
        query = query.filter(CategorieModel.name.ilike(f"%{name}%"))

    query = query.limit(limit).offset(offset)
    return (await db_session.execute(query)).scalars().all()


async def get_categorie_by_id(
    categorie_id: UUID, db_session: DataBaseDependencie
) -> CategorieOut:
    categorie: CategorieModel | None = (
        (await db_session.execute(select(CategorieModel).filter_by(id=categorie_id)))
        .scalars()
        .first()
    )
    if not categorie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Categorie with id {id} not found",
        )
    return categorie


async def get_categorie_by_name(
    categorie_name: str, db_session: DataBaseDependencie
) -> CategorieOut:
    categorie: CategorieModel | None = (
        (
            await db_session.execute(
                select(CategorieModel).filter_by(name=categorie_name)
            )
        )
        .scalars()
        .first()
    )

    if not categorie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Categorie not found with name: {categorie_name}",
        )

    return categorie


async def update_categorie(
    db_session: DataBaseDependencie,
    categorie_id: UUID,
    categorie_up: CategorieModel = Body(...),
):
    categorie: CategorieOut = await get_categorie_by_id(
        categorie_id=categorie_id,
        db_session=db_session,
    )
    categorie_update = categorie_up.model_dump(exclude_unset=True)

    for key, value in categorie_update.items():
        setattr(categorie, key, value)

    await db_session.commit()
    await db_session.refresh(categorie)

    return categorie


async def delete_categorie(db_session: DataBaseDependencie, categorie_id: UUID) -> None:
    categorie: CategorieOut = await get_categorie_by_id(
        categorie_id=categorie_id,
        db_session=db_session,
    )
    await db_session.delete(categorie)
    await db_session.commit()
