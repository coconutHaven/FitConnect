from enum import Enum

from pydantic import BaseModel, Field


class FitnessGoal(str, Enum):
    strength = "strength"
    hypertrophy = "hypertrophy"
    endurance = "endurance"
    weight_loss = "weight_loss"


class ExperienceLevel(str, Enum):
    beginner = "beginner"
    intermediate = "intermediate"
    advanced = "advanced"


class Equipment(str, Enum):
    bodyweight = "bodyweight"
    dumbbells = "dumbbells"
    barbell = "barbell"
    machines = "machines"
    cables = "cables"


class Limitation(str, Enum):
    knee = "knee"
    lower_back = "lower_back"
    shoulder = "shoulder"
    wrist = "wrist"


class UserProfile(BaseModel):
    fitness_goal: FitnessGoal
    experience_level: ExperienceLevel
    days_per_week: int = Field(ge=1, le=7)
    session_duration_minutes: int = Field(ge=15, le=120)
    available_equipment: list[Equipment]
    injuries_or_limitations: list[Limitation] = Field(default_factory=list)
