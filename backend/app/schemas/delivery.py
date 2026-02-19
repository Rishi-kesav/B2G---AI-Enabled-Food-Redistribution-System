from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime
from app.models.delivery import DeliveryStatus

class DeliveryBase(BaseModel):
    shelter_id: int
    pickup_instructions: Optional[str] = None
    dropoff_instructions: Optional[str] = None
    estimated_pickup_time: Optional[datetime] = None
    estimated_delivery_time: Optional[datetime] = None
    pickup_location: Optional[Dict[str, Any]] = None
    dropoff_location: Optional[Dict[str, Any]] = None
    distance_km: Optional[float] = None
    estimated_duration_min: Optional[int] = None

class DeliveryCreate(DeliveryBase):
    pass

class DeliveryUpdate(BaseModel):
    status: Optional[DeliveryStatus] = None
    pickup_instructions: Optional[str] = None
    dropoff_instructions: Optional[str] = None
    actual_pickup_time: Optional[datetime] = None
    actual_delivery_time: Optional[datetime] = None
    current_location: Optional[Dict[str, Any]] = None
    restaurant_rating: Optional[int] = None
    shelter_rating: Optional[int] = None
    volunteer_rating: Optional[int] = None
    notes: Optional[str] = None

class DeliveryInDBBase(DeliveryBase):
    id: int
    restaurant_id: int
    volunteer_id: Optional[int] = None
    status: DeliveryStatus
    actual_pickup_time: Optional[datetime] = None
    actual_delivery_time: Optional[datetime] = None
    current_location: Optional[Dict[str, Any]] = None
    actual_duration_min: Optional[int] = None
    restaurant_rating: Optional[int] = None
    shelter_rating: Optional[int] = None
    volunteer_rating: Optional[int] = None
    notes: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class Delivery(DeliveryInDBBase):
    pass
