from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text, Float, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class Shelter(Base):
    __tablename__ = "shelters"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    organization_name = Column(String, nullable=False)
    description = Column(Text)
    capacity = Column(Integer)  # Number of people the shelter can accommodate
    current_occupancy = Column(Integer, default=0)
    food_preferences = Column(JSON)  # List of preferred food types
    dietary_restrictions = Column(JSON)  # List of dietary restrictions
    storage_capacity_kg = Column(Float)  # In kilograms
    storage_available_kg = Column(Float)  # Available storage in kilograms
    serving_times = Column(JSON)  # e.g., {"breakfast": "08:00-09:00", "lunch": "12:00-13:00", "dinner": "18:00-19:00"}
    is_approved = Column(Boolean, default=False)
    verification_documents = Column(String)  # URL to verification documents
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="shelter")
    deliveries = relationship("Delivery", back_populates="shelter")

    def can_accept_delivery(self, food_items) -> bool:
        """Check if shelter can accept the delivery based on storage and preferences"""
        total_weight = sum(item.get('weight_kg', 0) for item in food_items)
        
        # Check storage capacity
        if self.storage_available_kg < total_weight:
            return False
            
        # Check food preferences if specified
        if self.food_preferences:
            for item in food_items:
                if item.get('food_type') not in self.food_preferences:
                    return False
                    
        return True

    def update_storage(self, weight_kg: float):
        """Update available storage after a delivery"""
        self.storage_available_kg = max(0, self.storage_available_kg - weight_kg)
