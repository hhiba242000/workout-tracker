from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, Numeric
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class WorkoutLog(Base):
    """Log of completed workouts."""
    
    __tablename__ = "workout_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    workout_plan_id = Column(Integer, ForeignKey("workout_plans.id"), nullable=True)
    scheduled_workout_id = Column(Integer, ForeignKey("scheduled_workouts.id"), nullable=True)
    completed_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, index=True)
    duration_minutes = Column(Integer, nullable=True)  # Total workout duration
    total_volume = Column(Numeric(10, 2), nullable=True)  # Calculated: sum of (sets × reps × weight)
    notes = Column(Text, nullable=True)
    rating = Column(Integer, nullable=True)  # 1-5 rating of workout satisfaction
    
    # Relationships
    user = relationship("User", back_populates="workout_logs")
    exercise_logs = relationship("ExerciseLog", back_populates="workout_log", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<WorkoutLog(id={self.id}, user_id={self.user_id}, completed_at={self.completed_at})>"


class ExerciseLog(Base):
    """Log of individual exercise performance within a workout."""
    
    __tablename__ = "exercise_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    workout_log_id = Column(Integer, ForeignKey("workout_logs.id", ondelete="CASCADE"), nullable=False)
    exercise_id = Column(Integer, ForeignKey("exercises.id"), nullable=False)
    sets_completed = Column(Integer, nullable=False)
    reps_completed = Column(Integer, nullable=False)
    weight_used = Column(Numeric(5, 2), nullable=True)
    duration_minutes = Column(Integer, nullable=True)  # For cardio
    notes = Column(Text, nullable=True)
    
    # Relationships
    workout_log = relationship("WorkoutLog", back_populates="exercise_logs")
    exercise = relationship("Exercise")
    
    def __repr__(self):
        return f"<ExerciseLog(id={self.id}, exercise_id={self.exercise_id}, sets={self.sets_completed})>"