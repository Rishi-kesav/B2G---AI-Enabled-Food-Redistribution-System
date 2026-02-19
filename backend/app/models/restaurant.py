from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text, Float
from sqlalchemy.orm import relationship
from datetime import datetime, time
import json
from app.core.database import Base

class Restaurant(Base):
    __tablename__ = "restaurants"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    restaurant_name = Column(String, nullable=False)
    description = Column(Text)
    cuisine_type = Column(String)
    operating_hours = Column(String)  # Stored as JSON string
    logo_url = Column(String)
    is_approved = Column(Boolean, default=False)
    rating = Column(Float, default=0.0)
    total_ratings = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="restaurant")
    food_items = relationship("FoodItem", back_populates="restaurant")
    deliveries = relationship("Delivery", back_populates="restaurant")

    def set_operating_hours(self, hours_dict):
        """Helper method to set operating hours as JSON string"""
        self.operating_hours = json.dumps(hours_dict)

    def get_operating_hours(self):
        """Helper method to get operating hours as dictionary"""
        return json.loads(self.operating_hours) if self.operating_hours else {}
