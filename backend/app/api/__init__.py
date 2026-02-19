# Main API router that includes all other routers
from fastapi import APIRouter

from . import auth, users, restaurants, volunteers, shelters, deliveries

api_router = APIRouter()
api_router.include_router(auth.router, tags=["Authentication"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(restaurants.router, prefix="/restaurants", tags=["Restaurants"])
api_router.include_router(volunteers.router, prefix="/volunteers", tags=["Volunteers"])
api_router.include_router(shelters.router, prefix="/shelters", tags=["Shelters"])
api_router.include_router(deliveries.router, prefix="/deliveries", tags=["Deliveries"])
