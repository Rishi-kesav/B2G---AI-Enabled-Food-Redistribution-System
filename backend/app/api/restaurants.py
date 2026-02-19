from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_active_user
from app.models.user import User
from app.models.restaurant import Restaurant
from app.schemas.restaurant import RestaurantCreate, RestaurantUpdate, Restaurant as RestaurantSchema

router = APIRouter()

@router.get("/", response_model=List[RestaurantSchema])
def read_restaurants(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve restaurants.
    """
    restaurants = db.query(Restaurant).offset(skip).limit(limit).all()
    return restaurants

@router.post("/", response_model=RestaurantSchema)
def create_restaurant(
    *,
    db: Session = Depends(get_db),
    restaurant_in: RestaurantCreate,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Create new restaurant.
    """
    if current_user.user_type != "restaurant":
        raise HTTPException(
            status_code=400, 
            detail="Only restaurant users can create restaurant profiles"
        )
    
    # Check if restaurant already exists for this user
    restaurant = db.query(Restaurant).filter(Restaurant.user_id == current_user.id).first()
    if restaurant:
        raise HTTPException(
            status_code=400,
            detail="Restaurant profile already exists for this user"
        )
    
    restaurant = Restaurant(
        user_id=current_user.id,
        restaurant_name=restaurant_in.restaurant_name,
        description=restaurant_in.description,
        cuisine_type=restaurant_in.cuisine_type,
        operating_hours=restaurant_in.operating_hours,
        logo_url=restaurant_in.logo_url,
    )
    db.add(restaurant)
    db.commit()
    db.refresh(restaurant)
    return restaurant

@router.get("/me", response_model=RestaurantSchema)
def read_my_restaurant(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
) -> Any:
    """
    Get current user's restaurant.
    """
    if current_user.user_type != "restaurant":
        raise HTTPException(
            status_code=400,
            detail="Only restaurant users have restaurant profiles"
        )
    
    restaurant = db.query(Restaurant).filter(Restaurant.user_id == current_user.id).first()
    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")
    return restaurant

@router.put("/me", response_model=RestaurantSchema)
def update_my_restaurant(
    *,
    db: Session = Depends(get_db),
    restaurant_in: RestaurantUpdate,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Update own restaurant.
    """
    if current_user.user_type != "restaurant":
        raise HTTPException(
            status_code=400,
            detail="Only restaurant users can update restaurant profiles"
        )
    
    restaurant = db.query(Restaurant).filter(Restaurant.user_id == current_user.id).first()
    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")
    
    restaurant_data = restaurant_in.dict(exclude_unset=True)
    for field, value in restaurant_data.items():
        setattr(restaurant, field, value)
    
    db.add(restaurant)
    db.commit()
    db.refresh(restaurant)
    return restaurant
