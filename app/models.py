from sqlalchemy import Column, Integer, Float, String, Date
from app.database import Base

class Sale(Base):
    __tablename__ = "sales"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, nullable=False)
    product_id = Column(Integer, nullable=False)
    product_name = Column(String, nullable=False)
    units_sold = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)
    promotion = Column(Integer, nullable=False)
    temperature = Column(Float, nullable=True)
    rain = Column(Integer, nullable=True)
    month = Column(Integer, nullable=False)