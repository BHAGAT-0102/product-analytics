from sqlalchemy.orm import Session
from sqlalchemy import func
from app import models, schemas

def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(**user.dict())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def create_product(db: Session, product: schemas.ProductCreate):
    db_product = models.Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def create_interaction(db: Session, interaction: schemas.InteractionCreate):
    db_int = models.Interaction(**interaction.dict())
    db.add(db_int)
    db.commit()
    return db_int

# Analytics Query: Popular Products (SQL Group By)
def get_popular_products(db: Session):
    return db.query(
        models.Product.name, 
        func.count(models.Interaction.id).label("count")
    ).join(models.Interaction).filter(
        models.Interaction.action_type == "buy"
    ).group_by(models.Product.name).order_by(func.count(models.Interaction.id).desc()).limit(5).all()