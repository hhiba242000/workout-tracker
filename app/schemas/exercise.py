from typing import Optional
from datetime import datetime
from pydantic import BaseModel, Field
from app.models.exercise import ExerciseCategory, MuscleGroup, DifficultyLevel


class ExerciseBase(BaseModel):
    """Base exercise schema."""
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    category: ExerciseCategory
    muscle_group: MuscleGroup
    equipment_needed: Optional[str] = None
    difficulty_level: DifficultyLevel = DifficultyLevel.BEGINNER


class ExerciseCreate(ExerciseBase):
    """Schema for creating an exercise."""
    pass


class Exercise(ExerciseBase):
    """Schema for returning exercise data."""
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


class ExerciseList(BaseModel):
    """Schema for listing exercises with pagination."""
    total: int
    exercises: list[Exercise]