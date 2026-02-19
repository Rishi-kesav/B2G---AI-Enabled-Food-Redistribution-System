from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_active_user
from app.models.user import User
from app.models.volunteer import Volunteer
from app.schemas.volunteer import VolunteerCreate, VolunteerUpdate, Volunteer as VolunteerSchema

router = APIRouter()

@router.get("/", response_model=List[VolunteerSchema])
def read_volunteers(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve volunteers.
    """
    volunteers = db.query(Volunteer).offset(skip).limit(limit).all()
    return volunteers

@router.post("/", response_model=VolunteerSchema)
def create_volunteer(
    *,
    db: Session = Depends(get_db),
    volunteer_in: VolunteerCreate,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Create new volunteer profile.
    """
    if current_user.user_type != "volunteer":
        raise HTTPException(
            status_code=400, 
            detail="Only volunteer users can create volunteer profiles"
        )
    
    # Check if volunteer already exists for this user
    volunteer = db.query(Volunteer).filter(Volunteer.user_id == current_user.id).first()
    if volunteer:
        raise HTTPException(
            status_code=400,
            detail="Volunteer profile already exists for this user"
        )
    
    volunteer = Volunteer(
        user_id=current_user.id,
        date_of_birth=volunteer_in.date_of_birth,
        id_proof_url=volunteer_in.id_proof_url,
        vehicle_type=volunteer_in.vehicle_type,
        vehicle_number=volunteer_in.vehicle_number,
        license_number=volunteer_in.license_number,
        license_expiry=volunteer_in.license_expiry,
        availability=volunteer_in.availability,
        max_distance_km=volunteer_in.max_distance_km,
    )
    db.add(volunteer)
    db.commit()
    db.refresh(volunteer)
    return volunteer

@router.get("/me", response_model=VolunteerSchema)
def read_my_volunteer(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
) -> Any:
    """
    Get current user's volunteer profile.
    """
    if current_user.user_type != "volunteer":
        raise HTTPException(
            status_code=400,
            detail="Only volunteer users have volunteer profiles"
        )
    
    volunteer = db.query(Volunteer).filter(Volunteer.user_id == current_user.id).first()
    if not volunteer:
        raise HTTPException(status_code=404, detail="Volunteer profile not found")
    return volunteer

@router.put("/me", response_model=VolunteerSchema)
def update_my_volunteer(
    *,
    db: Session = Depends(get_db),
    volunteer_in: VolunteerUpdate,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Update own volunteer profile.
    """
    if current_user.user_type != "volunteer":
        raise HTTPException(
            status_code=400,
            detail="Only volunteer users can update volunteer profiles"
        )
    
    volunteer = db.query(Volunteer).filter(Volunteer.user_id == current_user.id).first()
    if not volunteer:
        raise HTTPException(status_code=404, detail="Volunteer profile not found")
    
    volunteer_data = volunteer_in.dict(exclude_unset=True)
    for field, value in volunteer_data.items():
        setattr(volunteer, field, value)
    
    db.add(volunteer)
    db.commit()
    db.refresh(volunteer)
    return volunteer

@router.get("/available", response_model=List[VolunteerSchema])
def read_available_volunteers(
    db: Session = Depends(get_db),
) -> Any:
    """
    Get list of available volunteers for delivery assignments.
    """
    volunteers = db.query(Volunteer).filter(
        Volunteer.current_status == "available",
        Volunteer.is_verified == True
    ).all()
    return volunteers
