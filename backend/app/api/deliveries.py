from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_active_user
from app.models.user import User
from app.models.delivery import Delivery
from app.schemas.delivery import DeliveryCreate, DeliveryUpdate, Delivery as DeliverySchema

router = APIRouter()

@router.get("/", response_model=List[DeliverySchema])
def read_deliveries(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Retrieve deliveries based on user type.
    """
    if current_user.user_type == "admin":
        deliveries = db.query(Delivery).offset(skip).limit(limit).all()
    elif current_user.user_type == "restaurant":
        deliveries = db.query(Delivery).filter(
            Delivery.restaurant_id == current_user.restaurant.id
        ).offset(skip).limit(limit).all()
    elif current_user.user_type == "volunteer":
        deliveries = db.query(Delivery).filter(
            Delivery.volunteer_id == current_user.volunteer.id
        ).offset(skip).limit(limit).all()
    elif current_user.user_type == "shelter":
        deliveries = db.query(Delivery).filter(
            Delivery.shelter_id == current_user.shelter.id
        ).offset(skip).limit(limit).all()
    else:
        deliveries = []
    
    return deliveries

@router.post("/", response_model=DeliverySchema)
def create_delivery(
    *,
    db: Session = Depends(get_db),
    delivery_in: DeliveryCreate,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Create new delivery request (restaurant only).
    """
    if current_user.user_type != "restaurant":
        raise HTTPException(
            status_code=400, 
            detail="Only restaurant users can create delivery requests"
        )
    
    delivery = Delivery(
        restaurant_id=current_user.restaurant.id,
        shelter_id=delivery_in.shelter_id,
        pickup_instructions=delivery_in.pickup_instructions,
        dropoff_instructions=delivery_in.dropoff_instructions,
        estimated_pickup_time=delivery_in.estimated_pickup_time,
        estimated_delivery_time=delivery_in.estimated_delivery_time,
        pickup_location=delivery_in.pickup_location,
        dropoff_location=delivery_in.dropoff_location,
        distance_km=delivery_in.distance_km,
        estimated_duration_min=delivery_in.estimated_duration_min,
    )
    db.add(delivery)
    db.commit()
    db.refresh(delivery)
    return delivery

@router.get("/{delivery_id}", response_model=DeliverySchema)
def read_delivery(
    delivery_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
) -> Any:
    """
    Get delivery by id.
    """
    delivery = db.query(Delivery).filter(Delivery.id == delivery_id).first()
    if not delivery:
        raise HTTPException(status_code=404, detail="Delivery not found")
    
    # Check if user has permission to view this delivery
    if current_user.user_type == "restaurant" and delivery.restaurant_id != current_user.restaurant.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    elif current_user.user_type == "volunteer" and delivery.volunteer_id != current_user.volunteer.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    elif current_user.user_type == "shelter" and delivery.shelter_id != current_user.shelter.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    
    return delivery

@router.put("/{delivery_id}/assign", response_model=DeliverySchema)
def assign_delivery(
    delivery_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
) -> Any:
    """
    Assign delivery to current volunteer.
    """
    if current_user.user_type != "volunteer":
        raise HTTPException(
            status_code=400, 
            detail="Only volunteers can be assigned deliveries"
        )
    
    delivery = db.query(Delivery).filter(Delivery.id == delivery_id).first()
    if not delivery:
        raise HTTPException(status_code=404, detail="Delivery not found")
    
    if delivery.status != "pending":
        raise HTTPException(
            status_code=400, 
            detail="Delivery is not available for assignment"
        )
    
    delivery.volunteer_id = current_user.volunteer.id
    delivery.status = "assigned"
    
    db.add(delivery)
    db.commit()
    db.refresh(delivery)
    return delivery

@router.put("/{delivery_id}/status", response_model=DeliverySchema)
def update_delivery_status(
    delivery_id: int,
    status: str,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
) -> Any:
    """
    Update delivery status.
    """
    delivery = db.query(Delivery).filter(Delivery.id == delivery_id).first()
    if not delivery:
        raise HTTPException(status_code=404, detail="Delivery not found")
    
    # Check permissions
    if current_user.user_type == "volunteer" and delivery.volunteer_id != current_user.volunteer.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    elif current_user.user_type == "restaurant" and delivery.restaurant_id != current_user.restaurant.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    elif current_user.user_type == "shelter" and delivery.shelter_id != current_user.shelter.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    
    delivery.status = status
    delivery.update_status(status)
    
    db.add(delivery)
    db.commit()
    db.refresh(delivery)
    return delivery
