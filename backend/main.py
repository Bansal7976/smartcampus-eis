"""
FastAPI entry point.
"""
import sys

if sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import init_db
from ml.train import run_training
from scheduler import start_scheduler
from routers import readings, anomalies, alerts, dashboard, reports, forecast, chat


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    await run_training()
    start_scheduler()
    yield


app = FastAPI(title="SmartCampus EIS API", version="1.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

for router in [readings.router, anomalies.router, alerts.router, dashboard.router, reports.router, forecast.router, chat.router]:
    app.include_router(router, prefix="/api")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
