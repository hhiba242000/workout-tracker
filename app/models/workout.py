from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, Enum as SQLEnum, Numeric, Date, Time
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from app.database import Base


class WorkoutStatus(str, enum.Enum):
    """Status of scheduled workouts."""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    SKIPPED = "skipped"


class WorkoutPlan(Base):
    """Workout plan model."""
    
    __tablename__ = "workout_plans"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="workout_plans")
    exercises = relationship("WorkoutPlanExercise", back_populates="workout_plan", cascade="all, delete-orphan")
    scheduled_workouts = relationship("ScheduledWorkout", back_populates="workout_plan")
    
    def __repr__(self):
        return f"<WorkoutPlan(id={self.id}, name={self.name}, user_id={self.user_id})>"


class WorkoutPlanExercise(Base):
    """Junction table linking workout plans to exercises with specific parameters."""
    
    __tablename__ = "workout_plan_exercises"
    
    id = Column(Integer, primary_key=True, index=True)
    workout_plan_id = Column(Integer, ForeignKey("workout_plans.id", ondelete="CASCADE"), nullable=False)
    exercise_id = Column(Integer, ForeignKey("exercises.id"), nullable=False)
    sets = Column(Integer, nullable=False)
    reps = Column(Integer, nullable=False)
    weight = Column(Numeric(5, 2), nullable=True)  # Weight in kg or lbs
    duration_minutes = Column(Integer, nullable=True)  # For cardio exercises
    order_index = Column(Integer, default=0)  # Order of exercises in the plan
    rest_seconds = Column(Integer, default=60)  # Rest time between sets
    notes = Column(Text, nullable=True)
    
    # Relationships
    workout_plan = relationship("WorkoutPlan", back_populates="exercises")
    exercise = relationship("Exercise")
    
    def __repr__(self):
        return f"<WorkoutPlanExercise(id={self.id}, workout_plan_id={self.workout_plan_id}, exercise_id={self.exercise_id})>"


class ScheduledWorkout(Base):
    """Scheduled workout model."""
    
    __tablename__ = "scheduled_workouts"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    workout_plan_id = Column(Integer, ForeignKey("workout_plans.id"), nullable=False)
    scheduled_date = Column(Date, nullable=False, index=True)
    scheduled_time = Column(Time, nullable=True)
    status = Column(SQLEnum(WorkoutStatus), default=WorkoutStatus.PENDING, nullable=False)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="scheduled_workouts")
    workout_plan = relationship("WorkoutPlan", back_populates="scheduled_workouts")
    
    def __repr__(self):
        return f"<ScheduledWorkout(id={self.id}, date={self.scheduled_date}, status={self.status})>"