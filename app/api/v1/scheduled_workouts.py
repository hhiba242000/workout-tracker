from typing import Optional
from datetime import date
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_active_user
from app.crud import workout as crud_workout
from app.models.user import User
from app.models.workout import WorkoutStatus
from app.schemas.workout import (
    ScheduledWorkout,
    ScheduledWorkoutCreate,
    ScheduledWorkoutUpdate,
    ScheduledWorkoutList,
)

router = APIRouter()


@router.post("/", response_model=ScheduledWorkout, status_code=status.HTTP_201_CREATED)
def schedule_workout(
    scheduled_workout: ScheduledWorkoutCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """
    Schedule a workout for a specific date and time.
    
    - **workout_plan_id**: ID of the workout plan to schedule
    - **scheduled_date**: Date when the workout is scheduled
    - **scheduled_time**: Optional specific time for the workout
    - **notes**: Optional notes for this workout session
    """
    workout = crud_workout.create_scheduled_workout(db, scheduled_workout, current_user.id)
    if not workout:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workout plan not found",
        )
    return workout


@router.get("/", response_model=ScheduledWorkoutList)
def list_scheduled_workouts(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    status: Optional[WorkoutStatus] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """
    List scheduled workouts with optional filters.
    
    - **skip**: Number of records to skip
    - **limit**: Maximum number of records to return
    - **status**: Filter by workout status (pending, in_progress, completed, skipped)
    - **start_date**: Filter workouts from this date onwards
    - **end_date**: Filter workouts up to this date
    """
    workouts = crud_workout.get_scheduled_workouts(
        db, current_user.id, skip, limit, status, start_date, end_date
    )
    total = crud_workout.count_scheduled_workouts(
        db, current_user.id, status, start_date, end_date
    )
    
    return {"total": total, "scheduled_workouts": workouts}


@router.get("/upcoming", response_model=ScheduledWorkoutList)
def list_upcoming_workouts(
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get upcoming workouts (pending status, sorted by date)."""
    from datetime import date as dt_date
    
    workouts = crud_workout.get_scheduled_workouts(
        db,
        current_user.id,
        skip=0,
        limit=limit,
        status=WorkoutStatus.PENDING,
        start_date=dt_date.today(),
    )
    total = crud_workout.count_scheduled_workouts(
        db,
        current_user.id,
        status=WorkoutStatus.PENDING,
        start_date=dt_date.today(),
    )
    
    return {"total": total, "scheduled_workouts": workouts}


@router.get("/today", response_model=ScheduledWorkoutList)
def list_todays_workouts(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get workouts scheduled for today."""
    from datetime import date as dt_date
    
    today = dt_date.today()
    workouts = crud_workout.get_scheduled_workouts(
        db,
        current_user.id,
        skip=0,
        limit=100,
        start_date=today,
        end_date=today,
    )
    total = len(workouts)
    
    return {"total": total, "scheduled_workouts": workouts}


@router.get("/{scheduled_workout_id}", response_model=ScheduledWorkout)
def get_scheduled_workout(
    scheduled_workout_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get a specific scheduled workout."""
    workout = crud_workout.get_scheduled_workout(db, scheduled_workout_id, current_user.id)
    if not workout:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scheduled workout not found",
        )
    return workout


@router.put("/{scheduled_workout_id}", response_model=ScheduledWorkout)
def update_scheduled_workout(
    scheduled_workout_id: int,
    workout_update: ScheduledWorkoutUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Update a scheduled workout."""
    workout = crud_workout.update_scheduled_workout(
        db, scheduled_workout_id, current_user.id, workout_update
    )
    if not workout:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scheduled workout not found",
        )
    return workout


@router.patch("/{scheduled_workout_id}/status", response_model=ScheduledWorkout)
def update_workout_status(
    scheduled_workout_id: int,
    status: WorkoutStatus,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """
    Update only the status of a scheduled workout.
    
    - **status**: New status (pending, in_progress, completed, skipped)
    """
    workout_update = ScheduledWorkoutUpdate(status=status)
    workout = crud_workout.update_scheduled_workout(
        db, scheduled_workout_id, current_user.id, workout_update
    )
    if not workout:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scheduled workout not found",
        )
    return workout


@router.delete("/{scheduled_workout_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_scheduled_workout(
    scheduled_workout_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Cancel/delete a scheduled workout."""
    success = crud_workout.delete_scheduled_workout(db, scheduled_workout_id, current_user.id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scheduled workout not found",
        )