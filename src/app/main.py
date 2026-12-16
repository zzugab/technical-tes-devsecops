import logging
from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from app.api import ping, notes
from app.api.models import Base
from app.db import engine

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("crud")
Base.metadata.create_all(bind=engine)
app = FastAPI(title="DevSecOps Notes CRUD")
app.include_router(ping.router)
app.include_router(notes.router, prefix="/notes", tags=["notes"])

@app.get("/health", tags=["health"])
def health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except SQLAlchemyError:
        logger.warning("Database health check failed")
        raise HTTPException(status_code=503, detail="Database unavailable") from None
    return {"status": "healthy"}
