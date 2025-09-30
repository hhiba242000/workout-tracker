from sqlalchemy.orm import Session
from app.models.exercise import Exercise, ExerciseCategory, MuscleGroup, DifficultyLevel


def seed_exercises(db: Session):
    """Seed the database with common exercises."""
    
    # Check if exercises already exist
    if db.query(Exercise).count() > 0:
        print("Exercises already seeded!")
        return
    
    exercises = [
        # Chest exercises
        Exercise(
            name="Bench Press",
            description="Lie on a bench and press a barbell upward",
            category=ExerciseCategory.STRENGTH,
            muscle_group=MuscleGroup.CHEST,
            equipment_needed="Barbell, Bench",
            difficulty_level=DifficultyLevel.INTERMEDIATE
        ),
        Exercise(
            name="Push-ups",
            description="Classic bodyweight chest exercise",
            category=ExerciseCategory.STRENGTH,
            muscle_group=MuscleGroup.CHEST,
            equipment_needed="None",
            difficulty_level=DifficultyLevel.BEGINNER
        ),
        Exercise(
            name="Dumbbell Flyes",
            description="Lying dumbbell chest fly",
            category=ExerciseCategory.STRENGTH,
            muscle_group=MuscleGroup.CHEST,
            equipment_needed="Dumbbells, Bench",
            difficulty_level=DifficultyLevel.INTERMEDIATE
        ),
        
        # Back exercises
        Exercise(
            name="Deadlift",
            description="Lift a barbell from the ground to hip level",
            category=ExerciseCategory.STRENGTH,
            muscle_group=MuscleGroup.BACK,
            equipment_needed="Barbell",
            difficulty_level=DifficultyLevel.ADVANCED
        ),
        Exercise(
            name="Pull-ups",
            description="Hang from a bar and pull yourself up",
            category=ExerciseCategory.STRENGTH,
            muscle_group=MuscleGroup.BACK,
            equipment_needed="Pull-up bar",
            difficulty_level=DifficultyLevel.INTERMEDIATE
        ),
        Exercise(
            name="Bent Over Rows",
            description="Row a barbell while bent over",
            category=ExerciseCategory.STRENGTH,
            muscle_group=MuscleGroup.BACK,
            equipment_needed="Barbell",
            difficulty_level=DifficultyLevel.INTERMEDIATE
        ),
        
        # Leg exercises
        Exercise(
            name="Squats",
            description="Lower your body by bending knees and hips",
            category=ExerciseCategory.STRENGTH,
            muscle_group=MuscleGroup.LEGS,
            equipment_needed="Barbell (optional)",
            difficulty_level=DifficultyLevel.BEGINNER
        ),
        Exercise(
            name="Lunges",
            description="Step forward and lower your body",
            category=ExerciseCategory.STRENGTH,
            muscle_group=MuscleGroup.LEGS,
            equipment_needed="Dumbbells (optional)",
            difficulty_level=DifficultyLevel.BEGINNER
        ),
        Exercise(
            name="Leg Press",
            description="Press weight away using legs",
            category=ExerciseCategory.STRENGTH,
            muscle_group=MuscleGroup.LEGS,
            equipment_needed="Leg press machine",
            difficulty_level=DifficultyLevel.BEGINNER
        ),
        
        # Shoulder exercises
        Exercise(
            name="Overhead Press",
            description="Press a barbell overhead from shoulders",
            category=ExerciseCategory.STRENGTH,
            muscle_group=MuscleGroup.SHOULDERS,
            equipment_needed="Barbell",
            difficulty_level=DifficultyLevel.INTERMEDIATE
        ),
        Exercise(
            name="Lateral Raises",
            description="Raise dumbbells to the side",
            category=ExerciseCategory.STRENGTH,
            muscle_group=MuscleGroup.SHOULDERS,
            equipment_needed="Dumbbells",
            difficulty_level=DifficultyLevel.BEGINNER
        ),
        
        # Arms exercises
        Exercise(
            name="Bicep Curls",
            description="Curl dumbbells up to shoulders",
            category=ExerciseCategory.STRENGTH,
            muscle_group=MuscleGroup.ARMS,
            equipment_needed="Dumbbells",
            difficulty_level=DifficultyLevel.BEGINNER
        ),
        Exercise(
            name="Tricep Dips",
            description="Lower and raise body using triceps",
            category=ExerciseCategory.STRENGTH,
            muscle_group=MuscleGroup.ARMS,
            equipment_needed="Dip bars or bench",
            difficulty_level=DifficultyLevel.INTERMEDIATE
        ),
        
        # Core exercises
        Exercise(
            name="Plank",
            description="Hold a push-up position",
            category=ExerciseCategory.STRENGTH,
            muscle_group=MuscleGroup.CORE,
            equipment_needed="None",
            difficulty_level=DifficultyLevel.BEGINNER
        ),
        Exercise(
            name="Crunches",
            description="Lift shoulders off ground while lying on back",
            category=ExerciseCategory.STRENGTH,
            muscle_group=MuscleGroup.CORE,
            equipment_needed="None",
            difficulty_level=DifficultyLevel.BEGINNER
        ),
        Exercise(
            name="Russian Twists",
            description="Rotate torso side to side while seated",
            category=ExerciseCategory.STRENGTH,
            muscle_group=MuscleGroup.CORE,
            equipment_needed="Medicine ball (optional)",
            difficulty_level=DifficultyLevel.INTERMEDIATE
        ),
        
        # Cardio exercises
        Exercise(
            name="Running",
            description="Cardiovascular running exercise",
            category=ExerciseCategory.CARDIO,
            muscle_group=MuscleGroup.FULL_BODY,
            equipment_needed="None",
            difficulty_level=DifficultyLevel.BEGINNER
        ),
        Exercise(
            name="Cycling",
            description="Stationary or outdoor cycling",
            category=ExerciseCategory.CARDIO,
            muscle_group=MuscleGroup.LEGS,
            equipment_needed="Bicycle or stationary bike",
            difficulty_level=DifficultyLevel.BEGINNER
        ),
        Exercise(
            name="Jump Rope",
            description="Jumping rope for cardio",
            category=ExerciseCategory.CARDIO,
            muscle_group=MuscleGroup.FULL_BODY,
            equipment_needed="Jump rope",
            difficulty_level=DifficultyLevel.BEGINNER
        ),
        Exercise(
            name="Burpees",
            description="Full body explosive exercise",
            category=ExerciseCategory.CARDIO,
            muscle_group=MuscleGroup.FULL_BODY,
            equipment_needed="None",
            difficulty_level=DifficultyLevel.INTERMEDIATE
        ),
        
        # Flexibility exercises
        Exercise(
            name="Yoga Flow",
            description="Basic yoga sequence",
            category=ExerciseCategory.FLEXIBILITY,
            muscle_group=MuscleGroup.FULL_BODY,
            equipment_needed="Yoga mat",
            difficulty_level=DifficultyLevel.BEGINNER
        ),
        Exercise(
            name="Static Stretching",
            description="Hold stretches for flexibility",
            category=ExerciseCategory.FLEXIBILITY,
            muscle_group=MuscleGroup.FULL_BODY,
            equipment_needed="None",
            difficulty_level=DifficultyLevel.BEGINNER
        ),
    ]
    
    # Add all exercises to database
    db.add_all(exercises)
    db.commit()
    
    print(f"✅ Successfully seeded {len(exercises)} exercises!")


if __name__ == "__main__":
    # Allow running the seeder directly
    from app.database import SessionLocal
    db = SessionLocal()
    try:
        seed_exercises(db)
    finally:
        db.close()