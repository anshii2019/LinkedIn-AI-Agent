from fastapi import FastAPI
from .services.scheduler import start_scheduler

app = FastAPI(title="InfluenceOS Agent")

@app.on_event("startup")
def startup():
    start_scheduler()
