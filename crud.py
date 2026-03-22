from sqlalchemy.orm import Session
from models import Restaurants

def get_all_restaurant(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Restaurants).order_by(Restaurants.title.asc()).offset(skip).limit(limit).all()

def get_restaurant_by_id(db: Session, restaurant_id: int):
    return db.query(Restaurants).filter(Restaurants.id == restaurant_id).first()

def create_restaurant(db: Session, title: str, specialization: str, address: str = None, website: str = None, contact_phone: str = None):
    db_restaurant = Restaurants(title=title, specialization=specialization, address=address, website=website, contact_phone=contact_phone)
    db.add(db_restaurant)
    db.commit()
    db.refresh(db_restaurant)
    return db_restaurant

def update_todo(db: Session, restaurant_id: int, title: str, specialization: str, address: str = None, website: str = None, contact_phone: str = None):
    db_restaurant = db.query(Restaurants).filter(Restaurants.id == restaurant_id).first()

    if db_restaurant:
        if title is not None:
            db_restaurant.title = title
        if specialization is not None:
            db_restaurant.specialization = specialization
        if address is not None:
            db_restaurant.address = address
        if website is not None:
            db_restaurant.website = website
        if contact_phone is not None:
            db_restaurant.contact_phone = contact_phone

        db.commit()
        db.refresh(db_restaurant)
    
    return db_restaurant

def delete_restaurant(db: Session, restaurant_id: int):
    db_restaurant = db.query(Restaurants).filter(Restaurants.id == restaurant_id).first()

    if db_restaurant:
        db.delete(db_restaurant)
        db.commit()
    
    return db_restaurant

def search_restaurant_by_specialization(db: Session, specialization: str):
    return db.query(Restaurants).filter(Restaurants.specialization == specialization).all()

