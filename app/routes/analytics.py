from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app import crud

router = APIRouter()

@router.get("/popular")
def get_popular(db: Session = Depends(get_db)):
    results = crud.get_popular_products(db)
    # Format for JSON response
    return [{"product": name, "purchases": count} for name, count in results]