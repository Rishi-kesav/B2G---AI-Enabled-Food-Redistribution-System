from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Enum, JSON, Float
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.core.database import Base

class VehicleType(str, enum.Enum):
    BIKE = "bike"
    CAR = "car"
    SCOOTER = "scooter"
    TRUCK = "truck"
    NONE = "none"

class VolunteerStatus(str, enum.Enum):
    AVAILABLE = "available"
    UNAVAILABLE = "unavailable"
    ON_DELIVERY = "on_delivery"

class Volunteer(Base):
    __tablename__ = "volunteers"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    date_of_birth = Column(DateTime)
    id_proof_url = Column(String)  # URL to ID proof document
    vehicle_type = Column(Enum(VehicleType), default=VehicleType.NONE)
    vehicle_number = Column(String)
    license_number = Column(String)
    license_expiry = Column(DateTime)
    availability = Column(JSON)  # Stored as JSON: {"monday": ["morning", "evening"], ...}
    max_distance_km = Column(Integer, default=10)  # Maximum distance willing to travel
    current_status = Column(Enum(VolunteerStatus), default=VolunteerStatus.AVAILABLE)
    total_deliveries = Column(Integer, default=0)
    rating = Column(Float, default=0.0)
    is_verified = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="volunteer")
    deliveries = relationship("Delivery", back_populates="volunteer")

    def is_available(self) -> bool:
        """Check if volunteer is available for delivery"""
        return (
            self.current_status == VolunteerStatus.AVAILABLE 
            and self.is_verified 
            and (not self.license_expiry or self.license_expiry > datetime.utcnow())
        )
