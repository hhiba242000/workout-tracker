from typing import Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.crud import exercise as crud_exercise
from app.schemas.exercise import Exercise, ExerciseList
from app.models.exercise import ExerciseCategory, MuscleGroup

router = APIRouter()


@router.get("/", response_model=ExerciseList)
def list_exercises(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    category: Optional[ExerciseCategory] = None,
    muscle_group: Optional[MuscleGroup] = None,
    db: Session = Depends(get_db),
):
    """
    List all exercises with optional filters.
    
    - **skip**: Number of records to skip (pagination)
    - **limit**: Maximum number of records to return (max 100)
    - **category**: Filter by exercise category (cardio, strength, flexibility, balance)
    - **muscle_group**: Filter by muscle group
    """
    exercises = crud_exercise.get_exercises(
        db, skip=skip, limit=limit, category=category, muscle_group=muscle_group
    )
    total = crud_exercise.count_exercises(db, category=category, muscle_group=muscle_group)
    
    return {"total": total, "exercises": exercises}


@router.get("/{exercise_id}", response_model=Exercise)
def get_exercise(exercise_id: int, db: Session = Depends(get_db)):
    """Get a specific exercise by ID."""
    from fastapi import HTTPException, status
    
    exercise = crud_exercise.get_exercise(db, exercise_id)
    if not exercise:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exercise not found",
        )
    return exercise


@router.get("/categories/list", response_model=list[str])
def list_categories():
    """Get all available exercise categories."""
    return [category.value for category in ExerciseCategory]


@router.get("/muscle-groups/list", response_model=list[str])
def list_muscle_groups():
    """Get all available muscle groups."""
    return [group.value for group in MuscleGroup]