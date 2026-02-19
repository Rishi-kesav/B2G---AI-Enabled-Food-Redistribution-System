from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime

class ShelterBase(BaseModel):
    organization_name: str
    description: Optional[str] = None
    capacity: Optional[int] = None
    current_occupancy: Optional[int] = 0
    food_preferences: Optional[List[str]] = None
    dietary_restrictions: Optional[List[str]] = None
    storage_capacity_kg: Optional[float] = None
    storage_available_kg: Optional[float] = None
    serving_times: Optional[Dict[str, Any]] = None
    verification_documents: Optional[str] = None

class ShelterCreate(ShelterBase):
    pass

class ShelterUpdate(BaseModel):
    organization_name: Optional[str] = None
    description: Optional[str] = None
    capacity: Optional[int] = None
    current_occupancy: Optional[int] = None
    food_preferences: Optional[List[str]] = None
    dietary_restrictions: Optional[List[str]] = None
    storage_capacity_kg: Optional[float] = None
    storage_available_kg: Optional[float] = None
    serving_times: Optional[Dict[str, Any]] = None
    verification_documents: Optional[str] = None
    is_approved: Optional[bool] = None

class ShelterInDBBase(ShelterBase):
    id: int
    user_id: int
    is_approved: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class Shelter(ShelterInDBBase):
    pass
