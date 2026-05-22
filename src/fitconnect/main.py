from fastapi import FastAPI

from fitconnect.catalog import load_workouts
from fitconnect.models.workout import Workout

app = FastAPI(title="FitConnect", version="0.1.0")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/workouts", response_model=list[Workout])
def list_workouts():
    return list(load_workouts())
