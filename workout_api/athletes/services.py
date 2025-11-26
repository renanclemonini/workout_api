from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from fastapi import Body, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from workout_api.athletes.models import AthleteModel
from workout_api.athletes.schemas import AthleteIn, AthleteOut
from workout_api.categories.services import get_categorie_by_name
from workout_api.contrib.dependencies import DataBaseDependencie
from workout_api.training_center.services import get_training_center_by_name


async def create_athlete(
    db_session: DataBaseDependencie,
    athlete_in: AthleteIn = Body(...),
) -> AthleteOut:
    categorie = await get_categorie_by_name(
        categorie_name=athlete_in.categorie.name,
        db_session=db_session,
    )

    training_center = await get_training_center_by_name(
        tc_name=athlete_in.training_center.name,
        db_session=db_session,
    )
    athlete_out = AthleteOut(
        id=uuid4(),
        created_at=datetime.now(),
        **athlete_in.model_dump(),
    )
    athlete_model = AthleteModel(
        **athlete_out.model_dump(exclude={"categorie", "training_center"})
    )
    athlete_model.categorie_id = categorie.pk_id
    athlete_model.training_center_id = training_center.pk_id
    db_session.add(athlete_model)
    try:
        await db_session.commit()
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_303_SEE_OTHER,
            detail=f"Athlete already exists with cpf: {athlete_in.cpf}",
        )

    return athlete_out


async def get_all_athletes(
    db_session: DataBaseDependencie,
    name: Optional[str],
    cpf: Optional[str],
    limit: int = 0,
    offset: int = 0,
) -> list[AthleteOut]:
    query = select(AthleteModel)

    if name:
        query = query.filter(AthleteModel.name.ilike(f"%{name}%"))
    if cpf:
        query = query.filter(AthleteModel.cpf == cpf)

    query = query.limit(limit).offset(offset)

    athletes: list[AthleteModel] = (await db_session.execute(query)).scalars().all()
    return [AthleteOut.model_validate(athlete) for athlete in athletes]


async def get_athletes_by_id(
    db_session: DataBaseDependencie, athlete_id: UUID
) -> AthleteOut:
    athlete: AthleteOut | None = (
        (await db_session.execute(select(AthleteModel).filter_by(id=athlete_id)))
        .scalars()
        .first()
    )
    if not athlete:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Athlete not found with id: {athlete_id}",
        )
    return athlete


async def update_athlete(
    db_session: DataBaseDependencie,
    athlete_id: UUID,
    athlete_up: AthleteModel = Body(...),
):
    athlete: AthleteOut = await get_athletes_by_id(
        athlete_id=athlete_id,
        db_session=db_session,
    )
    athlete_update = athlete_up.model_dump(exclude_unset=True)

    for key, value in athlete_update.items():
        setattr(athlete, key, value)

    await db_session.commit()
    await db_session.refresh(athlete)

    return athlete


async def delete_athlete(db_session: DataBaseDependencie, athlete_id: UUID) -> None:
    athlete: AthleteOut = await get_athletes_by_id(
        athlete_id=athlete_id,
        db_session=db_session,
    )
    await db_session.delete(athlete)
    await db_session.commit()
