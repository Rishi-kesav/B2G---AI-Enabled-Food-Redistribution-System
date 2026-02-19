from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime
from app.models.volunteer import VehicleType, VolunteerStatus

class VolunteerBase(BaseModel):
    date_of_birth: Optional[datetime] = None
    id_proof_url: Optional[str] = None
    vehicle_type: Optional[VehicleType] = VehicleType.NONE
    vehicle_number: Optional[str] = None
    license_number: Optional[str] = None
    license_expiry: Optional[datetime] = None
    availability: Optional[Dict[str, Any]] = None
    max_distance_km: Optional[int] = 10

class VolunteerCreate(VolunteerBase):
    pass

class VolunteerUpdate(BaseModel):
    date_of_birth: Optional[datetime] = None
    id_proof_url: Optional[str] = None
    vehicle_type: Optional[VehicleType] = None
    vehicle_number: Optional[str] = None
    license_number: Optional[str] = None
    license_expiry: Optional[datetime] = None
    availability: Optional[Dict[str, Any]] = None
    max_distance_km: Optional[int] = None
    current_status: Optional[VolunteerStatus] = None
    is_verified: Optional[bool] = None

class VolunteerInDBBase(VolunteerBase):
    id: int
    user_id: int
    current_status: VolunteerStatus
    total_deliveries: int
    rating: float
    is_verified: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class Volunteer(VolunteerInDBBase):
    pass
