from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_active_user
from app.crud import workout as crud_workout
from app.models.user import User
from app.schemas.workout import (
    WorkoutPlan,
    WorkoutPlanCreate,
    WorkoutPlanUpdate,
    WorkoutPlanList,
    WorkoutPlanExercise,
    WorkoutPlanExerciseCreate,
    WorkoutPlanExerciseUpdate,
)

router = APIRouter()


@router.post("/", response_model=WorkoutPlan, status_code=status.HTTP_201_CREATED)
def create_workout_plan(
    workout_plan: WorkoutPlanCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """
    Create a new workout plan.
    
    - **name**: Name of the workout plan
    - **description**: Optional description
    """
    return crud_workout.create_workout_plan(db, workout_plan, current_user.id)


@router.get("/", response_model=WorkoutPlanList)
def list_workout_plans(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """
    List all workout plans for the current user.
    
    - **skip**: Number of records to skip
    - **limit**: Maximum number of records to return
    """
    workout_plans = crud_workout.get_workout_plans(db, current_user.id, skip, limit)
    total = crud_workout.count_workout_plans(db, current_user.id)
    
    return {"total": total, "workout_plans": workout_plans}


@router.get("/{workout_plan_id}", response_model=WorkoutPlan)
def get_workout_plan(
    workout_plan_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get a specific workout plan with all its exercises."""
    workout_plan = crud_workout.get_workout_plan(db, workout_plan_id, current_user.id)
    if not workout_plan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workout plan not found",
        )
    return workout_plan


@router.put("/{workout_plan_id}", response_model=WorkoutPlan)
def update_workout_plan(
    workout_plan_id: int,
    workout_plan_update: WorkoutPlanUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Update a workout plan."""
    workout_plan = crud_workout.update_workout_plan(
        db, workout_plan_id, current_user.id, workout_plan_update
    )
    if not workout_plan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workout plan not found",
        )
    return workout_plan


@router.delete("/{workout_plan_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_workout_plan(
    workout_plan_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Delete a workout plan."""
    success = crud_workout.delete_workout_plan(db, workout_plan_id, current_user.id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workout plan not found",
        )


# Exercise management within plans
@router.post(
    "/{workout_plan_id}/exercises",
    response_model=WorkoutPlanExercise,
    status_code=status.HTTP_201_CREATED,
)
def add_exercise_to_plan(
    workout_plan_id: int,
    exercise: WorkoutPlanExerciseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """
    Add an exercise to a workout plan.
    
    - **exercise_id**: ID of the exercise to add
    - **sets**: Number of sets
    - **reps**: Number of repetitions per set
    - **weight**: Optional weight in kg
    - **duration_minutes**: Optional duration for cardio exercises
    - **order_index**: Order of exercise in the plan
    - **rest_seconds**: Rest time between sets
    """
    plan_exercise = crud_workout.add_exercise_to_plan(
        db, workout_plan_id, current_user.id, exercise
    )
    if not plan_exercise:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workout plan not found",
        )
    return plan_exercise


@router.put("/exercises/{plan_exercise_id}", response_model=WorkoutPlanExercise)
def update_plan_exercise(
    plan_exercise_id: int,
    exercise_update: WorkoutPlanExerciseUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Update an exercise within a workout plan."""
    exercise = crud_workout.update_plan_exercise(
        db, plan_exercise_id, current_user.id, exercise_update
    )
    if not exercise:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exercise not found in plan",
        )
    return exercise


@router.delete("/exercises/{plan_exercise_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_exercise_from_plan(
    plan_exercise_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Remove an exercise from a workout plan."""
    success = crud_workout.remove_exercise_from_plan(db, plan_exercise_id, current_user.id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exercise not found in plan",
        )