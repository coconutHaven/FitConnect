import json
from functools import lru_cache
from pathlib import Path

from fitconnect.models.workout import Workout

DATA_DIR = Path(__file__).resolve().parents[2] / "data"
WORKOUTS_PATH = DATA_DIR / "workouts.json"


@lru_cache
def load_workouts() -> tuple[Workout, ...]:
    raw = json.loads(WORKOUTS_PATH.read_text())
    return tuple(Workout.model_validate(item) for item in raw)
