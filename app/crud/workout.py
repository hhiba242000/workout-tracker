from typing import Optional
from datetime import date
from sqlalchemy.orm import Session
from sqlalchemy import and_
from app.models.workout import (
    WorkoutPlan,
    WorkoutPlanExercise,
    ScheduledWorkout,
    WorkoutStatus,
)
from app.schemas.workout import (
    WorkoutPlanCreate,
    WorkoutPlanUpdate,
    WorkoutPlanExerciseCreate,
    WorkoutPlanExerciseUpdate,
    ScheduledWorkoutCreate,
    ScheduledWorkoutUpdate,
)


# WorkoutPlan CRUD
def get_workout_plans(
    db: Session, user_id: int, skip: int = 0, limit: int = 100
) -> list[WorkoutPlan]:
    """Get all workout plans for a user."""
    return (
        db.query(WorkoutPlan)
        .filter(WorkoutPlan.user_id == user_id)
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_workout_plan(
    db: Session, workout_plan_id: int, user_id: int
) -> Optional[WorkoutPlan]:
    """Get a specific workout plan."""
    return (
        db.query(WorkoutPlan)
        .filter(
            and_(
                WorkoutPlan.id == workout_plan_id,
                WorkoutPlan.user_id == user_id,
            )
        )
        .first()
    )


def create_workout_plan(
    db: Session, workout_plan: WorkoutPlanCreate, user_id: int
) -> WorkoutPlan:
    """Create a new workout plan."""
    db_workout_plan = WorkoutPlan(
        **workout_plan.model_dump(),
        user_id=user_id,
    )
    db.add(db_workout_plan)
    db.commit()
    db.refresh(db_workout_plan)
    return db_workout_plan


def update_workout_plan(
    db: Session,
    workout_plan_id: int,
    user_id: int,
    workout_plan_update: WorkoutPlanUpdate,
) -> Optional[WorkoutPlan]:
    """Update a workout plan."""
    db_workout_plan = get_workout_plan(db, workout_plan_id, user_id)
    if not db_workout_plan:
        return None
    
    update_data = workout_plan_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_workout_plan, field, value)
    
    db.commit()
    db.refresh(db_workout_plan)
    return db_workout_plan


def delete_workout_plan(
    db: Session, workout_plan_id: int, user_id: int
) -> bool:
    """Delete a workout plan."""
    db_workout_plan = get_workout_plan(db, workout_plan_id, user_id)
    if not db_workout_plan:
        return False
    
    db.delete(db_workout_plan)
    db.commit()
    return True


def count_workout_plans(db: Session, user_id: int) -> int:
    """Count workout plans for a user."""
    return db.query(WorkoutPlan).filter(WorkoutPlan.user_id == user_id).count()


# WorkoutPlanExercise CRUD
def add_exercise_to_plan(
    db: Session,
    workout_plan_id: int,
    user_id: int,
    exercise_data: WorkoutPlanExerciseCreate,
) -> Optional[WorkoutPlanExercise]:
    """Add an exercise to a workout plan."""
    # Verify the workout plan belongs to the user
    workout_plan = get_workout_plan(db, workout_plan_id, user_id)
    if not workout_plan:
        return None
    
    db_exercise = WorkoutPlanExercise(
        **exercise_data.model_dump(),
        workout_plan_id=workout_plan_id,
    )
    db.add(db_exercise)
    db.commit()
    db.refresh(db_exercise)
    return db_exercise


def update_plan_exercise(
    db: Session,
    plan_exercise_id: int,
    user_id: int,
    exercise_update: WorkoutPlanExerciseUpdate,
) -> Optional[WorkoutPlanExercise]:
    """Update an exercise in a workout plan."""
    db_exercise = (
        db.query(WorkoutPlanExercise)
        .join(WorkoutPlan)
        .filter(
            and_(
                WorkoutPlanExercise.id == plan_exercise_id,
                WorkoutPlan.user_id == user_id,
            )
        )
        .first()
    )
    
    if not db_exercise:
        return None
    
    update_data = exercise_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_exercise, field, value)
    
    db.commit()
    db.refresh(db_exercise)
    return db_exercise


def remove_exercise_from_plan(
    db: Session, plan_exercise_id: int, user_id: int
) -> bool:
    """Remove an exercise from a workout plan."""
    db_exercise = (
        db.query(WorkoutPlanExercise)
        .join(WorkoutPlan)
        .filter(
            and_(
                WorkoutPlanExercise.id == plan_exercise_id,
                WorkoutPlan.user_id == user_id,
            )
        )
        .first()
    )
    
    if not db_exercise:
        return False
    
    db.delete(db_exercise)
    db.commit()
    return True


# ScheduledWorkout CRUD
def get_scheduled_workouts(
    db: Session,
    user_id: int,
    skip: int = 0,
    limit: int = 100,
    status: Optional[WorkoutStatus] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
) -> list[ScheduledWorkout]:
    """Get scheduled workouts with optional filters."""
    query = db.query(ScheduledWorkout).filter(ScheduledWorkout.user_id == user_id)
    
    if status:
        query = query.filter(ScheduledWorkout.status == status)
    
    if start_date:
        query = query.filter(ScheduledWorkout.scheduled_date >= start_date)
    
    if end_date:
        query = query.filter(ScheduledWorkout.scheduled_date <= end_date)
    
    return query.order_by(ScheduledWorkout.scheduled_date).offset(skip).limit(limit).all()


def get_scheduled_workout(
    db: Session, scheduled_workout_id: int, user_id: int
) -> Optional[ScheduledWorkout]:
    """Get a specific scheduled workout."""
    return (
        db.query(ScheduledWorkout)
        .filter(
            and_(
                ScheduledWorkout.id == scheduled_workout_id,
                ScheduledWorkout.user_id == user_id,
            )
        )
        .first()
    )


def create_scheduled_workout(
    db: Session, scheduled_workout: ScheduledWorkoutCreate, user_id: int
) -> Optional[ScheduledWorkout]:
    """Create a scheduled workout."""
    # Verify the workout plan belongs to the user
    workout_plan = get_workout_plan(db, scheduled_workout.workout_plan_id, user_id)
    if not workout_plan:
        return None
    
    db_scheduled_workout = ScheduledWorkout(
        **scheduled_workout.model_dump(),
        user_id=user_id,
    )
    db.add(db_scheduled_workout)
    db.commit()
    db.refresh(db_scheduled_workout)
    return db_scheduled_workout


def update_scheduled_workout(
    db: Session,
    scheduled_workout_id: int,
    user_id: int,
    workout_update: ScheduledWorkoutUpdate,
) -> Optional[ScheduledWorkout]:
    """Update a scheduled workout."""
    db_workout = get_scheduled_workout(db, scheduled_workout_id, user_id)
    if not db_workout:
        return None
    
    update_data = workout_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_workout, field, value)
    
    db.commit()
    db.refresh(db_workout)
    return db_workout


def delete_scheduled_workout(
    db: Session, scheduled_workout_id: int, user_id: int
) -> bool:
    """Delete a scheduled workout."""
    db_workout = get_scheduled_workout(db, scheduled_workout_id, user_id)
    if not db_workout:
        return False
    
    db.delete(db_workout)
    db.commit()
    return True


def count_scheduled_workouts(
    db: Session,
    user_id: int,
    status: Optional[WorkoutStatus] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
) -> int:
    """Count scheduled workouts with optional filters."""
    query = db.query(ScheduledWorkout).filter(ScheduledWorkout.user_id == user_id)
    
    if status:
        query = query.filter(ScheduledWorkout.status == status)
    
    if start_date:
        query = query.filter(ScheduledWorkout.scheduled_date >= start_date)
    
    if end_date:
        query = query.filter(ScheduledWorkout.scheduled_date <= end_date)
    
    return query.count()