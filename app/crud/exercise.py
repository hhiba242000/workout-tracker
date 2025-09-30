from typing import Optional
from sqlalchemy.orm import Session
from app.models.exercise import Exercise, ExerciseCategory, MuscleGroup


def get_exercises(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    category: Optional[ExerciseCategory] = None,
    muscle_group: Optional[MuscleGroup] = None,
) -> list[Exercise]:
    """Get a list of exercises with optional filters."""
    query = db.query(Exercise)
    
    if category:
        query = query.filter(Exercise.category == category)
    
    if muscle_group:
        query = query.filter(Exercise.muscle_group == muscle_group)
    
    return query.offset(skip).limit(limit).all()


def get_exercise(db: Session, exercise_id: int) -> Optional[Exercise]:
    """Get a specific exercise by ID."""
    return db.query(Exercise).filter(Exercise.id == exercise_id).first()


def count_exercises(
    db: Session,
    category: Optional[ExerciseCategory] = None,
    muscle_group: Optional[MuscleGroup] = None,
) -> int:
    """Count exercises with optional filters."""
    query = db.query(Exercise)
    
    if category:
        query = query.filter(Exercise.category == category)
    
    if muscle_group:
        query = query.filter(Exercise.muscle_group == muscle_group)
    
    return query.count()