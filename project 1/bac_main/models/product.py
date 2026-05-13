from sqlalchemy import Column,Integer,String,Float,ForeignKey
from database import Base

class Product(Base):
    __tablename__="products"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(30),nullable=False)
    price=Column(Float,nullable=False)
    category_id=Column(Integer,ForeignKey("categories.id"),nullable=False)
    stock=Column(Integer,default=0)
    description=Column(String,nullable=True)
