from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from typing import List
import uvicorn
import os

from app.api import auth, users, restaurants, volunteers, shelters, deliveries
from app.core.database import engine, get_db
from app.core.config import settings

# Create database tables
from app.models import Base
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Food Rescue Platform API",
             description="API for the Food Rescue Platform",
             version="1.0.0")

# CORS middleware configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(users.router, prefix="/api/users", tags=["Users"])
app.include_router(restaurants.router, prefix="/api/restaurants", tags=["Restaurants"])
app.include_router(volunteers.router, prefix="/api/volunteers", tags=["Volunteers"])
app.include_router(shelters.router, prefix="/api/shelters", tags=["Shelters"])
app.include_router(deliveries.router, prefix="/api/deliveries", tags=["Deliveries"])

# Health check endpoint
@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "version": "1.0.0"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
