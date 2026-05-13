from sqlalchemy import Column,String,Integer
from database import Base
class Category(Base):
    __tablename__="categories"
    id=Column(Integer,primary_key=True, index=True)
    name=Column(String(50),nullable=False)
    description=Column(String,nullable=True)