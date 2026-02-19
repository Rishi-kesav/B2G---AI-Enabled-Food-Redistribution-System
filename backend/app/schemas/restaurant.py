from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class RestaurantBase(BaseModel):
    restaurant_name: str
    description: Optional[str] = None
    cuisine_type: Optional[str] = None
    operating_hours: Optional[str] = None
    logo_url: Optional[str] = None

class RestaurantCreate(RestaurantBase):
    pass

class RestaurantUpdate(BaseModel):
    restaurant_name: Optional[str] = None
    description: Optional[str] = None
    cuisine_type: Optional[str] = None
    operating_hours: Optional[str] = None
    logo_url: Optional[str] = None
    is_approved: Optional[bool] = None

class RestaurantInDBBase(RestaurantBase):
    id: int
    user_id: int
    is_approved: bool
    rating: float
    total_ratings: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class Restaurant(RestaurantInDBBase):
    pass
