from typing import Optional
from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, Field
from app.schemas.exercise import Exercise


# ExerciseLog Schemas
class ExerciseLogBase(BaseModel):
    """Base schema for exercise logs."""
    exercise_id: int
    sets_completed: int = Field(..., ge=0, le=100)
    reps_completed: int = Field(..., ge=0, le=1000)
    weight_used: Optional[Decimal] = Field(None, ge=0, le=10000)
    duration_minutes: Optional[int] = Field(None, ge=0, le=1000)
    notes: Optional[str] = None


class ExerciseLogCreate(ExerciseLogBase):
    """Schema for creating an exercise log."""
    pass


class ExerciseLog(ExerciseLogBase):
    """Schema for returning exercise log data."""
    id: int
    workout_log_id: int
    exercise: Exercise
    
    class Config:
        from_attributes = True


# WorkoutLog Schemas
class WorkoutLogBase(BaseModel):
    """Base schema for workout logs."""
    workout_plan_id: Optional[int] = None
    scheduled_workout_id: Optional[int] = None
    duration_minutes: Optional[int] = Field(None, ge=0, le=1000)
    notes: Optional[str] = None
    rating: Optional[int] = Field(None, ge=1, le=5)


class WorkoutLogCreate(WorkoutLogBase):
    """Schema for creating a workout log."""
    exercises: list[ExerciseLogCreate] = []


class WorkoutLogUpdate(BaseModel):
    """Schema for updating a workout log."""
    duration_minutes: Optional[int] = Field(None, ge=0, le=1000)
    notes: Optional[str] = None
    rating: Optional[int] = Field(None, ge=1, le=5)


class WorkoutLog(WorkoutLogBase):
    """Schema for returning workout log data."""
    id: int
    user_id: int
    completed_at: datetime
    total_volume: Optional[Decimal] = None
    exercise_logs: list[ExerciseLog] = []
    
    class Config:
        from_attributes = True


class WorkoutLogList(BaseModel):
    """Schema for listing workout logs."""
    total: int
    workout_logs: list[WorkoutLog]


# Progress Report Schemas
class ProgressSummary(BaseModel):
    """Overall workout statistics."""
    total_workouts: int
    total_exercises: int
    total_volume: Decimal
    average_duration: Optional[float] = None
    average_rating: Optional[float] = None
    current_streak: int
    longest_streak: int


class ExerciseProgress(BaseModel):
    """Progress for a specific exercise."""
    exercise_id: int
    exercise_name: str
    total_sessions: int
    max_weight: Optional[Decimal] = None
    total_reps: int
    total_sets: int
    average_reps_per_set: float
    recent_workouts: list[dict]


class PersonalRecord(BaseModel):
    """Personal record for an exercise."""
    exercise_id: int
    exercise_name: str
    max_weight: Optional[Decimal] = None
    max_reps: int
    achieved_at: datetime