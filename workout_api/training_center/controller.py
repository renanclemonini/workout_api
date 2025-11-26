from typing import Optional
from uuid import UUID

from fastapi import APIRouter, Body, Query, status

from workout_api.contrib.dependencies import DataBaseDependencie
from workout_api.training_center.schemas import TrainingCenterIn, TrainingCenterOut
from workout_api.training_center.services import (
    create_training_center,
    delete_training_center,
    get_all_training_centers,
    get_training_center_by_id,
    update_training_center,
)

router = APIRouter()


@router.post(
    "/",
    summary="Create New Training Center",
    status_code=status.HTTP_201_CREATED,
    response_model=TrainingCenterOut,
)
async def post(
    db_session: DataBaseDependencie,
    tc_in: TrainingCenterIn = Body(...),
) -> TrainingCenterOut:
    return await create_training_center(
        db_session=db_session,
        training_center_in=tc_in,
    )


@router.get(
    "/",
    summary="Retrieve Training Centers List",
    status_code=status.HTTP_200_OK,
    response_model=list[TrainingCenterOut],
)
async def get(
    db_session: DataBaseDependencie,
    name: Optional[str] = Query(None, description="Filter by Name"),
    limit: int = Query(10, ge=1, le=100, description="Quantity Per Page"),
    offset: int = Query(0, ge=0, description="Records to skip"),
) -> list[TrainingCenterOut]:
    return await get_all_training_centers(
        db_session=db_session,
        name=name,
        limit=limit,
        offset=offset,
    )


@router.get(
    "/{id}",
    summary="Retrieve Training Center By ID",
    status_code=status.HTTP_200_OK,
    response_model=TrainingCenterOut,
)
async def get_by_id(
    tc_id: UUID,
    db_session: DataBaseDependencie,
) -> TrainingCenterOut:
    return await get_training_center_by_id(
        tc_id=tc_id,
        db_session=db_session,
    )


@router.patch(
    "/{id}",
    summary="Update Training Center",
    response_model=TrainingCenterOut,
    status_code=status.HTTP_200_OK,
)
async def update(
    db_session: DataBaseDependencie,
    tc_id: UUID,
    tc_in: TrainingCenterIn = Body(...),
) -> TrainingCenterOut:
    return await update_training_center(
        db_session=db_session,
        training_center_id=tc_id,
        training_center_up=tc_in,
    )


@router.delete(
    "/{id}",
    summary="Delete Training Center",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete(
    db_session: DataBaseDependencie,
    tc_id: UUID,
) -> None:
    await delete_training_center(db_session=db_session, training_center_id=tc_id)
