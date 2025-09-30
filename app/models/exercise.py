from sqlalchemy import Column, Integer, String, Text, Enum as SQLEnum, DateTime
from sqlalchemy.sql import func
import enum
from app.database import Base


class ExerciseCategory(str, enum.Enum):
    """Exercise categories."""
    CARDIO = "cardio"
    STRENGTH = "strength"
    FLEXIBILITY = "flexibility"
    BALANCE = "balance"


class MuscleGroup(str, enum.Enum):
    """Muscle groups targeted by exercises."""
    CHEST = "chest"
    BACK = "back"
    LEGS = "legs"
    SHOULDERS = "shoulders"
    ARMS = "arms"
    CORE = "core"
    FULL_BODY = "full_body"


class DifficultyLevel(str, enum.Enum):
    """Exercise difficulty levels."""
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


class Exercise(Base):
    """Exercise model for the exercise library."""
    
    __tablename__ = "exercises"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    description = Column(Text, nullable=True)
    category = Column(SQLEnum(ExerciseCategory), nullable=False)
    muscle_group = Column(SQLEnum(MuscleGroup), nullable=False)
    equipment_needed = Column(String, nullable=True)
    difficulty_level = Column(SQLEnum(DifficultyLevel), default=DifficultyLevel.BEGINNER)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    def __repr__(self):
        return f"<Exercise(id={self.id}, name={self.name}, category={self.category})>"