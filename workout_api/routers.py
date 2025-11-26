from fastapi import APIRouter

from workout_api.athletes.controller import router as athlete_router
from workout_api.categories.controller import router as categorie_router
from workout_api.training_center.controller import router as tc_router

api_router = APIRouter()
api_router.include_router(
    athlete_router,
    prefix="/athletes",
    tags=["Athletes"],
)
api_router.include_router(
    categorie_router,
    prefix="/categories",
    tags=["Categories"],
)
api_router.include_router(
    tc_router,
    prefix="/training_centers",
    tags=["Training Centers"],
)
