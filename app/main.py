from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.routes import ingestion, analytics
from app.database import engine, Base

# Create Tables (Normally done via Alembic, but this is fine for MVP)
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(ingestion.router, prefix="/api", tags=["Ingestion"])
app.include_router(analytics.router, prefix="/api", tags=["Analytics"])

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home():
    return FileResponse("templates/index.html")

@app.get("/dashboard")
def dashboard():
    return FileResponse("templates/dashboard.html")