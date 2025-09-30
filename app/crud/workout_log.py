from typing import Optional
from datetime import datetime, timedelta, date
from sqlalchemy.orm import Session
from sqlalchemy import func, desc, and_
from decimal import Decimal

from app.models.workout_log import WorkoutLog, ExerciseLog
from app.models.exercise import Exercise
from app.schemas.workout_log import WorkoutLogCreate, WorkoutLogUpdate


def create_workout_log(
    db: Session, workout_log: WorkoutLogCreate, user_id: int
) -> WorkoutLog:
    """Create a new workout log with exercise logs."""
    # Calculate total volume
    total_volume = Decimal(0)
    for exercise in workout_log.exercises:
        if exercise.weight_used:
            total_volume += Decimal(exercise.sets_completed * exercise.reps_completed) * exercise.weight_used
    
    # Create workout log
    db_workout_log = WorkoutLog(
        user_id=user_id,
        workout_plan_id=workout_log.workout_plan_id,
        scheduled_workout_id=workout_log.scheduled_workout_id,
        duration_minutes=workout_log.duration_minutes,
        total_volume=total_volume,
        notes=workout_log.notes,
        rating=workout_log.rating,
    )
    db.add(db_workout_log)
    db.flush()  # Get the ID without committing
    
    # Create exercise logs
    for exercise_data in workout_log.exercises:
        exercise_log = ExerciseLog(
            workout_log_id=db_workout_log.id,
            **exercise_data.model_dump()
        )
        db.add(exercise_log)
    
    db.commit()
    db.refresh(db_workout_log)
    return db_workout_log


def get_workout_logs(
    db: Session,
    user_id: int,
    skip: int = 0,
    limit: int = 100,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
) -> list[WorkoutLog]:
    """Get workout logs with optional date filters."""
    query = db.query(WorkoutLog).filter(WorkoutLog.user_id == user_id)
    
    if start_date:
        query = query.filter(func.date(WorkoutLog.completed_at) >= start_date)
    
    if end_date:
        query = query.filter(func.date(WorkoutLog.completed_at) <= end_date)
    
    return query.order_by(desc(WorkoutLog.completed_at)).offset(skip).limit(limit).all()


def get_workout_log(
    db: Session, workout_log_id: int, user_id: int
) -> Optional[WorkoutLog]:
    """Get a specific workout log."""
    return (
        db.query(WorkoutLog)
        .filter(and_(WorkoutLog.id == workout_log_id, WorkoutLog.user_id == user_id))
        .first()
    )


def update_workout_log(
    db: Session,
    workout_log_id: int,
    user_id: int,
    workout_log_update: WorkoutLogUpdate,
) -> Optional[WorkoutLog]:
    """Update a workout log."""
    db_workout_log = get_workout_log(db, workout_log_id, user_id)
    if not db_workout_log:
        return None
    
    update_data = workout_log_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_workout_log, field, value)
    
    db.commit()
    db.refresh(db_workout_log)
    return db_workout_log


def delete_workout_log(db: Session, workout_log_id: int, user_id: int) -> bool:
    """Delete a workout log."""
    db_workout_log = get_workout_log(db, workout_log_id, user_id)
    if not db_workout_log:
        return False
    
    db.delete(db_workout_log)
    db.commit()
    return True


def count_workout_logs(
    db: Session,
    user_id: int,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
) -> int:
    """Count workout logs with optional filters."""
    query = db.query(WorkoutLog).filter(WorkoutLog.user_id == user_id)
    
    if start_date:
        query = query.filter(func.date(WorkoutLog.completed_at) >= start_date)
    
    if end_date:
        query = query.filter(func.date(WorkoutLog.completed_at) <= end_date)
    
    return query.count()


# Analytics Functions
def get_progress_summary(db: Session, user_id: int) -> dict:
    """Get overall progress summary for a user."""
    total_workouts = db.query(WorkoutLog).filter(WorkoutLog.user_id == user_id).count()
    
    total_exercises = (
        db.query(func.count(ExerciseLog.id))
        .join(WorkoutLog)
        .filter(WorkoutLog.user_id == user_id)
        .scalar()
    ) or 0
    
    total_volume = (
        db.query(func.sum(WorkoutLog.total_volume))
        .filter(WorkoutLog.user_id == user_id)
        .scalar()
    ) or Decimal(0)
    
    avg_duration = (
        db.query(func.avg(WorkoutLog.duration_minutes))
        .filter(WorkoutLog.user_id == user_id)
        .scalar()
    )
    
    avg_rating = (
        db.query(func.avg(WorkoutLog.rating))
        .filter(WorkoutLog.user_id == user_id)
        .scalar()
    )
    
    # Calculate streaks
    current_streak = calculate_current_streak(db, user_id)
    longest_streak = calculate_longest_streak(db, user_id)
    
    return {
        "total_workouts": total_workouts,
        "total_exercises": total_exercises,
        "total_volume": total_volume,
        "average_duration": float(avg_duration) if avg_duration else None,
        "average_rating": float(avg_rating) if avg_rating else None,
        "current_streak": current_streak,
        "longest_streak": longest_streak,
    }


def get_exercise_progress(db: Session, user_id: int, exercise_id: int) -> Optional[dict]:
    """Get progress for a specific exercise."""
    exercise = db.query(Exercise).filter(Exercise.id == exercise_id).first()
    if not exercise:
        return None
    
    # Get all logs for this exercise
    exercise_logs = (
        db.query(ExerciseLog)
        .join(WorkoutLog)
        .filter(
            and_(
                WorkoutLog.user_id == user_id,
                ExerciseLog.exercise_id == exercise_id,
            )
        )
        .all()
    )
    
    if not exercise_logs:
        return None
    
    total_sessions = len(exercise_logs)
    max_weight = max((log.weight_used for log in exercise_logs if log.weight_used), default=None)
    total_reps = sum(log.reps_completed for log in exercise_logs)
    total_sets = sum(log.sets_completed for log in exercise_logs)
    avg_reps_per_set = total_reps / total_sets if total_sets > 0 else 0
    
    # Get recent workouts (last 10)
    recent = (
        db.query(ExerciseLog, WorkoutLog.completed_at)
        .join(WorkoutLog)
        .filter(
            and_(
                WorkoutLog.user_id == user_id,
                ExerciseLog.exercise_id == exercise_id,
            )
        )
        .order_by(desc(WorkoutLog.completed_at))
        .limit(10)
        .all()
    )
    
    recent_workouts = [
        {
            "date": workout_date.isoformat(),
            "sets": log.sets_completed,
            "reps": log.reps_completed,
            "weight": float(log.weight_used) if log.weight_used else None,
        }
        for log, workout_date in recent
    ]
    
    return {
        "exercise_id": exercise_id,
        "exercise_name": exercise.name,
        "total_sessions": total_sessions,
        "max_weight": max_weight,
        "total_reps": total_reps,
        "total_sets": total_sets,
        "average_reps_per_set": avg_reps_per_set,
        "recent_workouts": recent_workouts,
    }


def get_personal_records(db: Session, user_id: int) -> list[dict]:
    """Get personal records (PRs) for all exercises."""
    # Get max weight for each exercise
    prs = (
        db.query(
            Exercise.id,
            Exercise.name,
            func.max(ExerciseLog.weight_used).label("max_weight"),
            func.max(ExerciseLog.reps_completed).label("max_reps"),
        )
        .join(ExerciseLog)
        .join(WorkoutLog)
        .filter(WorkoutLog.user_id == user_id)
        .group_by(Exercise.id, Exercise.name)
        .all()
    )
    
    result = []
    for pr in prs:
        # Get the date when the PR was achieved
        pr_log = (
            db.query(WorkoutLog.completed_at)
            .join(ExerciseLog)
            .filter(
                and_(
                    WorkoutLog.user_id == user_id,
                    ExerciseLog.exercise_id == pr.id,
                    ExerciseLog.weight_used == pr.max_weight,
                )
            )
            .order_by(desc(WorkoutLog.completed_at))
            .first()
        )
        
        result.append({
            "exercise_id": pr.id,
            "exercise_name": pr.name,
            "max_weight": pr.max_weight,
            "max_reps": pr.max_reps,
            "achieved_at": pr_log[0] if pr_log else None,
        })
    
    return result


def calculate_current_streak(db: Session, user_id: int) -> int:
    """Calculate current workout streak (consecutive days)."""
    today = date.today()
    streak = 0
    check_date = today
    
    while True:
        workout_count = (
            db.query(WorkoutLog)
            .filter(
                and_(
                    WorkoutLog.user_id == user_id,
                    func.date(WorkoutLog.completed_at) == check_date,
                )
            )
            .count()
        )
        
        if workout_count > 0:
            streak += 1
            check_date -= timedelta(days=1)
        else:
            break
    
    return streak


def calculate_longest_streak(db: Session, user_id: int) -> int:
    """Calculate longest workout streak ever."""
    # Get all unique workout dates
    workout_dates = (
        db.query(func.date(WorkoutLog.completed_at).label("workout_date"))
        .filter(WorkoutLog.user_id == user_id)
        .distinct()
        .order_by("workout_date")
        .all()
    )
    
    if not workout_dates:
        return 0
    
    max_streak = 1
    current_streak = 1
    
    for i in range(1, len(workout_dates)):
        prev_date = workout_dates[i - 1][0]
        curr_date = workout_dates[i][0]
        
        if (curr_date - prev_date).days == 1:
            current_streak += 1
            max_streak = max(max_streak, current_streak)
        else:
            current_streak = 1
    
    return max_streak