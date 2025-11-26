from datetime import UTC, datetime
from typing import Optional
from uuid import UUID, uuid4

from fastapi import APIRouter, Body, HTTPException, Query, status

from workout_api.athletes.models import AthleteModel
from workout_api.athletes.schemas import AthleteIn, AthleteOut, AthleteUpdate
from workout_api.athletes.services import (
    create_athlete,
    delete_athlete,
    get_all_athletes,
    get_athletes_by_id,
    update_athlete,
)
from workout_api.contrib.dependencies import DataBaseDependencie

router = APIRouter()


@router.post(
    "/",
    summary="Create New Athlete",
    response_model=AthleteOut,
    status_code=status.HTTP_201_CREATED,
)
async def post(
    db_session: DataBaseDependencie,
    athlete_in: AthleteIn = Body(...),
) -> AthleteOut:
    return await create_athlete(
        db_session=db_session,
        athlete_in=athlete_in,
    )


@router.get(
    "/",
    summary="Retrieve list of Athletes",
    response_model=list[AthleteOut],
    status_code=status.HTTP_200_OK,
)
async def get_all(
    db_session: DataBaseDependencie,
    name: Optional[str] = Query(None, description="Filter by Name"),
    cpf: Optional[str] = Query(None, description="Filter by CPF"),
    limit: int = Query(10, ge=1, le=100, description="Quantity Per Page"),
    offset: int = Query(0, ge=0, description="Records to skip"),
) -> list[AthleteOut]:
    return await get_all_athletes(
        db_session=db_session,
        name=name,
        cpf=cpf,
        limit=limit,
        offset=offset,
    )


@router.get(
    "/{id}",
    summary="Retrieve list of Athletes",
    response_model=AthleteOut,
)
async def get_athlete_by_id(
    db_session: DataBaseDependencie,
    athlete_id: UUID,
    status_code=status.HTTP_200_OK,
) -> AthleteOut:
    return await get_athletes_by_id(
        db_session=db_session,
        athlete_id=athlete_id,
    )


@router.patch(
    "/{id}",
    summary="Update Athlete",
    response_model=AthleteOut,
    status_code=status.HTTP_200_OK,
)
async def update_athlete_by_id(
    db_session: DataBaseDependencie,
    athlete_id: UUID,
    athlete_in: AthleteUpdate = Body(...),
) -> AthleteOut:
    return await update_athlete(
        db_session=db_session,
        athlete_id=athlete_id,
        athlete_up=athlete_in,
    )


@router.delete(
    "/{id}",
    summary="Delete Athlete",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_athlete_by_id(
    db_session: DataBaseDependencie,
    athlete_id: UUID,
) -> None:
    await delete_athlete(db_session=db_session, athlete_id=athlete_id)
