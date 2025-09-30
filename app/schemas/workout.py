from typing import Optional
from datetime import datetime, date, time
from decimal import Decimal
from pydantic import BaseModel, Field
from app.models.workout import WorkoutStatus
from app.schemas.exercise import Exercise


# WorkoutPlanExercise Schemas
class WorkoutPlanExerciseBase(BaseModel):
    """Base schema for workout plan exercises."""
    exercise_id: int
    sets: int = Field(..., ge=1, le=100)
    reps: int = Field(..., ge=1, le=1000)
    weight: Optional[Decimal] = Field(None, ge=0, le=10000)
    duration_minutes: Optional[int] = Field(None, ge=1, le=1000)
    order_index: int = Field(default=0, ge=0)
    rest_seconds: int = Field(default=60, ge=0, le=600)
    notes: Optional[str] = None


class WorkoutPlanExerciseCreate(WorkoutPlanExerciseBase):
    """Schema for adding an exercise to a workout plan."""
    pass


class WorkoutPlanExerciseUpdate(BaseModel):
    """Schema for updating an exercise in a workout plan."""
    sets: Optional[int] = Field(None, ge=1, le=100)
    reps: Optional[int] = Field(None, ge=1, le=1000)
    weight: Optional[Decimal] = Field(None, ge=0, le=10000)
    duration_minutes: Optional[int] = Field(None, ge=1, le=1000)
    order_index: Optional[int] = Field(None, ge=0)
    rest_seconds: Optional[int] = Field(None, ge=0, le=600)
    notes: Optional[str] = None


class WorkoutPlanExercise(WorkoutPlanExerciseBase):
    """Schema for returning workout plan exercise data."""
    id: int
    workout_plan_id: int
    exercise: Exercise
    
    class Config:
        from_attributes = True


# WorkoutPlan Schemas
class WorkoutPlanBase(BaseModel):
    """Base schema for workout plans."""
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None


class WorkoutPlanCreate(WorkoutPlanBase):
    """Schema for creating a workout plan."""
    pass


class WorkoutPlanUpdate(BaseModel):
    """Schema for updating a workout plan."""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = None


class WorkoutPlan(WorkoutPlanBase):
    """Schema for returning workout plan data."""
    id: int
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    exercises: list[WorkoutPlanExercise] = []
    
    class Config:
        from_attributes = True


class WorkoutPlanList(BaseModel):
    """Schema for listing workout plans."""
    total: int
    workout_plans: list[WorkoutPlan]


# ScheduledWorkout Schemas
class ScheduledWorkoutBase(BaseModel):
    """Base schema for scheduled workouts."""
    workout_plan_id: int
    scheduled_date: date
    scheduled_time: Optional[time] = None
    notes: Optional[str] = None


class ScheduledWorkoutCreate(ScheduledWorkoutBase):
    """Schema for creating a scheduled workout."""
    pass


class ScheduledWorkoutUpdate(BaseModel):
    """Schema for updating a scheduled workout."""
    scheduled_date: Optional[date] = None
    scheduled_time: Optional[time] = None
    status: Optional[WorkoutStatus] = None
    notes: Optional[str] = None


class ScheduledWorkout(ScheduledWorkoutBase):
    """Schema for returning scheduled workout data."""
    id: int
    user_id: int
    status: WorkoutStatus
    created_at: datetime
    updated_at: Optional[datetime] = None
    workout_plan: WorkoutPlan
    
    class Config:
        from_attributes = True


class ScheduledWorkoutList(BaseModel):
    """Schema for listing scheduled workouts."""
    total: int
    scheduled_workouts: list[ScheduledWorkout]