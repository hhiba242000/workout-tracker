from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_db
from app.models import User

# Import routers
from app.api.v1 import (
    auth,
    exercises,
    workout_plans,
    scheduled_workouts,
    workout_logs,
    reports,
)

# Create FastAPI application
app = FastAPI(
    title=settings.app_name,
    description="A comprehensive API for tracking workouts and monitoring fitness progress",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
            "https://myapp.com",
            "https://www.myapp.com",
            "https://admin.myapp.com",
            ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "PATCH"],
    allow_headers=["Content-Type", "Authorization"],
    )

# Include routers
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(exercises.router, prefix="/api/v1/exercises", tags=["Exercises"])
app.include_router(workout_plans.router, prefix="/api/v1/workout-plans", tags=["Workout Plans"])
app.include_router(scheduled_workouts.router, prefix="/api/v1/scheduled-workouts", tags=["Scheduled Workouts"])
app.include_router(workout_logs.router, prefix="/api/v1/workout-logs", tags=["Workout Logs"])
app.include_router(reports.router, prefix="/api/v1/reports", tags=["Reports & Analytics"])


@app.get("/", tags=["Root"])
def read_root():
    """Welcome endpoint."""
    return {
        "message": "Welcome to Workout Tracker API",
        "version": "1.0.0",
        "docs": "/docs",
        "status": "running"
    }


@app.get("/health", tags=["Health"])
def health_check():
    """Health check endpoint for monitoring."""
    return {
        "status": "healthy",
        "app_name": settings.app_name,
        "debug_mode": settings.debug,
        "database": "connected"
    }


@app.get("/db-test", tags=["Health"])
def test_database(db: Session = Depends(get_db)):
    """Test database connection by counting users."""
    try:
        user_count = db.query(User).count()
        return {
            "status": "database connected",
            "user_count": user_count,
            "message": "Database is working correctly!"
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


@app.on_event("startup")
async def startup_event():
    """Run on application startup."""
    print(f"🚀 {settings.app_name} is starting...")
    print(f"📚 API Documentation: http://localhost:{settings.port}/docs")
    print(f"💾 Database: {settings.database_url}")


@app.on_event("shutdown")
async def shutdown_event():
    """Run on application shutdown."""
    print(f"👋 {settings.app_name} is shutting down...")