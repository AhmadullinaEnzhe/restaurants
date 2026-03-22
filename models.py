from sqlalchemy import Column, Integer, String
from database import Base

class Restaurants(Base):
    __tablename__ = "restaurants"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    specialization = Column(String(100), nullable=False)
    address = Column(String(200))
    website = Column(String(100))
    contact_phone = Column(String(14))

    def __repr__(self):
        return f"<Restaurants(title={self.title})>"