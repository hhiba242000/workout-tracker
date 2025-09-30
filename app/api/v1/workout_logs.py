from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_active_user
from app.crud import workout_log as crud_workout_log
from app.models.user import User
from app.schemas.workout_log import (
    ProgressSummary,
    ExerciseProgress,
    PersonalRecord,
)

router = APIRouter()


@router.get("/summary", response_model=ProgressSummary)
def get_progress_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """
    Get overall workout statistics and progress summary.
    
    Returns:
    - Total workouts completed
    - Total exercises performed
    - Total volume (weight × reps × sets)
    - Average workout duration
    - Average workout rating
    - Current workout streak (consecutive days)
    - Longest workout streak ever
    """
    summary = crud_workout_log.get_progress_summary(db, current_user.id)
    return summary


@router.get("/progress/exercise/{exercise_id}", response_model=ExerciseProgress)
def get_exercise_progress(
    exercise_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """
    Get detailed progress for a specific exercise.
    
    Returns:
    - Total sessions performed
    - Maximum weight lifted
    - Total reps and sets
    - Average reps per set
    - Recent workout history (last 10 sessions)
    """
    progress = crud_workout_log.get_exercise_progress(db, current_user.id, exercise_id)
    if not progress:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No progress found for this exercise",
        )
    return progress


@router.get("/personal-records", response_model=list[PersonalRecord])
def get_personal_records(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """
    Get personal records (PRs) for all exercises.
    
    Returns maximum weight and reps achieved for each exercise,
    along with the date when the record was set.
    """
    prs = crud_workout_log.get_personal_records(db, current_user.id)
    return prs


@router.get("/streaks")
def get_workout_streaks(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """
    Get detailed streak information.
    
    Returns:
    - Current streak (consecutive days with workouts)
    - Longest streak ever achieved
    """
    current_streak = crud_workout_log.calculate_current_streak(db, current_user.id)
    longest_streak = crud_workout_log.calculate_longest_streak(db, current_user.id)
    
    return {
        "current_streak": current_streak,
        "longest_streak": longest_streak,
        "message": f"You're on a {current_streak}-day streak! Keep it up!" if current_streak > 0 else "Start your streak today!"
    }