from sqlalchemy import Column, Integer, String, Float
from database import Base


class Sneaker(Base):
    __tablename__ = "sneakers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    colorway = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    size = Column(Float, nullable=False)

    # Challenge 2: Add brand_id foreign key and relationship here
