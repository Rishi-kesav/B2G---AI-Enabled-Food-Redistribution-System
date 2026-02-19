from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Enum, Text
from sqlalchemy.orm import relationship
from datetime import datetime, timedelta
import enum
from app.core.database import Base

class FoodCategory(str, enum.Enum):
    VEGETARIAN = "vegetarian"
    VEGAN = "vegan"
    MEAT = "meat"
    DAIRY = "dairy"
    BAKERY = "bakery"
    PRODUCE = "produce"
    PREPARED = "prepared"
    PACKAGED = "packaged"
    OTHER = "other"

class FoodItemStatus(str, enum.Enum):
    AVAILABLE = "available"
    RESERVED = "reserved"
    PICKED_UP = "picked_up"
    DELIVERED = "delivered"
    EXPIRED = "expired"
    DONATED = "donated"
    DISCARDED = "discarded"

class FoodItem(Base):
    __tablename__ = "food_items"

    id = Column(Integer, primary_key=True, index=True)
    restaurant_id = Column(Integer, ForeignKey("restaurants.id"), nullable=False)
    delivery_id = Column(Integer, ForeignKey("deliveries.id"), nullable=True)
    name = Column(String, nullable=False)
    description = Column(Text)
    quantity = Column(Integer, default=1)
    weight_kg = Column(Float)  # Weight in kilograms
    food_category = Column(Enum(FoodCategory), nullable=False)
    ingredients = Column(Text)  # Comma-separated list of ingredients
    allergens = Column(Text)  # Comma-separated list of allergens
    preparation_time = Column(DateTime, default=datetime.utcnow)
    expiry_time = Column(DateTime)
    storage_instructions = Column(Text)
    status = Column(Enum(FoodItemStatus), default=FoodItemStatus.AVAILABLE)
    image_url = Column(String)  # URL to food item image
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    restaurant = relationship("Restaurant", back_populates="food_items")
    delivery = relationship("Delivery", back_populates="food_items")

    @property
    def is_expired(self) -> bool:
        """Check if the food item has expired"""
        if not self.expiry_time:
            return False
        return datetime.utcnow() > self.expiry_time

    @property
    def time_until_expiry(self) -> timedelta:
        """Return time remaining until expiry"""
        if not self.expiry_time:
            return timedelta.max
        return self.expiry_time - datetime.utcnow()

    def get_nutritional_info(self) -> dict:
        """Return nutritional information (to be implemented with actual data)"""
        return {
            "calories": 0,  # kcal
            "protein_g": 0,
            "carbs_g": 0,
            "fat_g": 0,
            # Add more nutritional fields as needed
        }
