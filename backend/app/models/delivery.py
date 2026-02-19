from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Enum, Text, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.core.database import Base

class DeliveryStatus(str, enum.Enum):
    PENDING = "pending"           # Created but not yet assigned
    ASSIGNED = "assigned"         # Assigned to a volunteer
    PICKED_UP = "picked_up"       # Food picked up from restaurant
    IN_TRANSIT = "in_transit"     # On the way to shelter
    DELIVERED = "delivered"       # Successfully delivered
    CANCELLED = "cancelled"       # Delivery was cancelled
    FAILED = "failed"             # Delivery failed (e.g., volunteer couldn't complete)

class Delivery(Base):
    __tablename__ = "deliveries"

    id = Column(Integer, primary_key=True, index=True)
    restaurant_id = Column(Integer, ForeignKey("restaurants.id"), nullable=False)
    volunteer_id = Column(Integer, ForeignKey("volunteers.id"), nullable=True)
    shelter_id = Column(Integer, ForeignKey("shelters.id"), nullable=False)
    
    # Delivery details
    status = Column(Enum(DeliveryStatus), default=DeliveryStatus.PENDING)
    pickup_instructions = Column(Text)
    dropoff_instructions = Column(Text)
    estimated_pickup_time = Column(DateTime)
    actual_pickup_time = Column(DateTime)
    estimated_delivery_time = Column(DateTime)
    actual_delivery_time = Column(DateTime)
    
    # Location tracking (can be updated in real-time)
    pickup_location = Column(JSON)  # { "lat": 0.0, "lng": 0.0 }
    dropoff_location = Column(JSON)  # { "lat": 0.0, "lng": 0.0 }
    current_location = Column(JSON)  # For real-time tracking
    
    # Delivery metrics
    distance_km = Column(Float)  # Estimated distance in kilometers
    estimated_duration_min = Column(Integer)  # Estimated duration in minutes
    actual_duration_min = Column(Integer)  # Actual duration in minutes
    
    # Feedback and ratings
    restaurant_rating = Column(Integer, nullable=True)  # 1-5 stars
    shelter_rating = Column(Integer, nullable=True)  # 1-5 stars
    volunteer_rating = Column(Integer, nullable=True)  # 1-5 stars
    notes = Column(Text)  # Any additional notes about the delivery
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    restaurant = relationship("Restaurant", back_populates="deliveries")
    volunteer = relationship("Volunteer", back_populates="deliveries")
    shelter = relationship("Shelter", back_populates="deliveries")
    food_items = relationship("FoodItem", back_populates="delivery")

    @property
    def total_food_weight(self) -> float:
        """Calculate total weight of all food items in this delivery"""
        return sum(item.weight_kg for item in self.food_items if item.weight_kg)

    def update_status(self, new_status: DeliveryStatus):
        """Update delivery status and set appropriate timestamps"""
        self.status = new_status
        now = datetime.utcnow()
        
        if new_status == DeliveryStatus.PICKED_UP:
            self.actual_pickup_time = now
        elif new_status == DeliveryStatus.DELIVERED:
            self.actual_delivery_time = now
            if self.actual_pickup_time:
                self.actual_duration_min = int((now - self.actual_pickup_time).total_seconds() / 60)

    def get_delivery_route(self) -> dict:
        """Get delivery route information (for mapping)"""
        return {
            "pickup": self.pickup_location,
            "dropoff": self.dropoff_location,
            "current": self.current_location,
            "waypoints": []  # Can be populated with actual route waypoints
        }
