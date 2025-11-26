from typing import Optional
from uuid import UUID, uuid4

from fastapi import Body, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from workout_api.contrib.dependencies import DataBaseDependencie
from workout_api.training_center.models import TrainingCenterModel
from workout_api.training_center.schemas import TrainingCenterIn, TrainingCenterOut


async def create_training_center(
    db_session: DataBaseDependencie, training_center_in: TrainingCenterIn
) -> TrainingCenterOut:
    tc_out = TrainingCenterOut(id=uuid4(), **training_center_in.model_dump())
    tc_model = TrainingCenterModel(**tc_out.model_dump())
    db_session.add(tc_model)
    try:
        await db_session.commit()
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_303_SEE_OTHER,
            detail=f"There is already a training center with that name: {training_center_in.name}",
        )

    return tc_out


async def get_all_training_centers(
    db_session: DataBaseDependencie,
    name: Optional[str],
    limit: int = 0,
    offset: int = 0,
) -> TrainingCenterOut:
    query = select(TrainingCenterModel)

    if name:
        query = query.filter(TrainingCenterModel.name.ilike(f"%{name}%"))

    query = query.limit(limit).offset(offset)

    return (await db_session.execute(query)).scalars().all()


async def get_training_center_by_id(
    tc_id: UUID, db_session: DataBaseDependencie
) -> TrainingCenterOut:
    training_center: TrainingCenterModel | None = (
        (await db_session.execute(select(TrainingCenterModel).filter_by(id=tc_id)))
        .scalars()
        .first()
    )
    if not training_center:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Training Center not found with id: {tc_id}",
        )
    return training_center


async def get_training_center_by_name(
    tc_name: str, db_session: DataBaseDependencie
) -> TrainingCenterOut:
    training_center: TrainingCenterModel | None = (
        (await db_session.execute(select(TrainingCenterModel).filter_by(name=tc_name)))
        .scalars()
        .first()
    )
    if not training_center:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Training Center not found with name: {tc_name}",
        )
    return training_center


async def update_training_center(
    db_session: DataBaseDependencie,
    training_center_id: UUID,
    training_center_up: TrainingCenterModel = Body(...),
):
    training_center: TrainingCenterOut = await get_training_center_by_id(
        tc_id=training_center_id,
        db_session=db_session,
    )
    categorie_update = training_center_up.model_dump(exclude_unset=True)

    for key, value in categorie_update.items():
        setattr(training_center, key, value)

    await db_session.commit()
    await db_session.refresh(training_center)

    return training_center


async def delete_training_center(
    db_session: DataBaseDependencie,
    training_center_id: UUID,
) -> None:
    training_center: TrainingCenterOut = await get_training_center_by_id(
        tc_id=training_center_id,
        db_session=db_session,
    )
    await db_session.delete(training_center)
    await db_session.commit()
    await db_session.commit()
    await db_session.commit()
    await db_session.commit()
