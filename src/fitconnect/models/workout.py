from pydantic import BaseModel, Field

from fitconnect.models.user import Equipment, ExperienceLevel, FitnessGoal, Limitation


class Workout(BaseModel):
    id: str
    name: str
    description: str = ""
    goal_tags: list[FitnessGoal]
    muscle_groups: list[str]
    equipment_required: list[Equipment]
    difficulty: ExperienceLevel
    duration_minutes: int = Field(ge=15, le=120)
    contraindications: list[Limitation] = Field(default_factory=list)
