from fastapi import FastAPI

from app.api.routes_runs import router as runs_router
from app.database import Base, engine

# Create all database tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Running Log API",
    description="A REST API for logging runs and analyzing training data.",
    version="1.0.0",
)

# Mount the runs router
app.include_router(runs_router)


@app.get("/health")
def health_check():
    return {"status": "healthy"}