from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    description = Column(String, nullable=True)

    image_url = Column(String, nullable=True)

    price = Column(Float, nullable=False)


    stock = Column(Integer, nullable=False)   #This represents how many items are available.

    category_id = Column(              #This is our foreign key
        Integer,
        ForeignKey("categories.id"),
        nullable=False
    )

    category = relationship("Category")