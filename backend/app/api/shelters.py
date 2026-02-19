from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_active_user
from app.models.user import User
from app.models.shelter import Shelter
from app.schemas.shelter import ShelterCreate, ShelterUpdate, Shelter as ShelterSchema

router = APIRouter()

@router.get("/", response_model=List[ShelterSchema])
def read_shelters(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve shelters.
    """
    shelters = db.query(Shelter).offset(skip).limit(limit).all()
    return shelters

@router.post("/", response_model=ShelterSchema)
def create_shelter(
    *,
    db: Session = Depends(get_db),
    shelter_in: ShelterCreate,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Create new shelter.
    """
    if current_user.user_type != "shelter":
        raise HTTPException(
            status_code=400, 
            detail="Only shelter users can create shelter profiles"
        )
    
    # Check if shelter already exists for this user
    shelter = db.query(Shelter).filter(Shelter.user_id == current_user.id).first()
    if shelter:
        raise HTTPException(
            status_code=400,
            detail="Shelter profile already exists for this user"
        )
    
    shelter = Shelter(
        user_id=current_user.id,
        organization_name=shelter_in.organization_name,
        description=shelter_in.description,
        capacity=shelter_in.capacity,
        current_occupancy=shelter_in.current_occupancy,
        food_preferences=shelter_in.food_preferences,
        dietary_restrictions=shelter_in.dietary_restrictions,
        storage_capacity_kg=shelter_in.storage_capacity_kg,
        storage_available_kg=shelter_in.storage_available_kg,
        serving_times=shelter_in.serving_times,
        verification_documents=shelter_in.verification_documents,
    )
    db.add(shelter)
    db.commit()
    db.refresh(shelter)
    return shelter

@router.get("/me", response_model=ShelterSchema)
def read_my_shelter(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
) -> Any:
    """
    Get current user's shelter.
    """
    if current_user.user_type != "shelter":
        raise HTTPException(
            status_code=400,
            detail="Only shelter users have shelter profiles"
        )
    
    shelter = db.query(Shelter).filter(Shelter.user_id == current_user.id).first()
    if not shelter:
        raise HTTPException(status_code=404, detail="Shelter not found")
    return shelter

@router.put("/me", response_model=ShelterSchema)
def update_my_shelter(
    *,
    db: Session = Depends(get_db),
    shelter_in: ShelterUpdate,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Update own shelter.
    """
    if current_user.user_type != "shelter":
        raise HTTPException(
            status_code=400,
            detail="Only shelter users can update shelter profiles"
        )
    
    shelter = db.query(Shelter).filter(Shelter.user_id == current_user.id).first()
    if not shelter:
        raise HTTPException(status_code=404, detail="Shelter not found")
    
    shelter_data = shelter_in.dict(exclude_unset=True)
    for field, value in shelter_data.items():
        setattr(shelter, field, value)
    
    db.add(shelter)
    db.commit()
    db.refresh(shelter)
    return shelter
