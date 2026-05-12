from fastapi import APIRouter ,HTTPException,Depends
from sqlalchemy.orm import Session
from typing  import List

from database import get_db
from models.product import Product
from models.user import User
from schemas.product import ProductCreate
from dependencies import get_current_user
router=APIRouter() 

@router.get("/products",response_model=List[ProductCreate])
def get_products(
    db:Session=Depends(get_db),
    current_user=Depends(get_current_user)
):
    return db.query(Product).all()
@router.post("/products",status_code=201 ,response_model=ProductCreate)
def create_products(
    data:ProductCreate,
    db:Session=Depends(get_db),
    current_user=Depends(get_current_user)
):
    role=db.query(User).filter(User.role=="Admin").first()
    if  current_user.role!="Admin":
        raise HTTPException(status_code=400,detail="access denined")
    product=Product(**data.dict())


    db.add(product)
    db.commit()
    db.refresh(product)
    return product
@router.put("/products/{id}",response_model=ProductCreate)
def update_products(
    data:ProductCreate,
    product_id=int,
    db:Session=Depends(get_db),
    current_user=Depends(get_current_user)
):
    role=db.query(User).filter(User.role=="Admin").first()
    if  current_user.role!="Admin":
        raise HTTPException(status_code=400,detail="access denined")
    product=db.query(Product).filter(Product.id==product_id).first()
    if not product:
        raise HTTPException(status_code=404 , detail="product not found")
    product.name=data.name
    product.price=data.price
    product.category_id=data.category_id
    product.stock=data.stock
    product.description=data.description
    db.commit()
    db.refresh(product)
    return product
@router.delete("/products/{id}")
def delete_product(
    product_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(get_current_user)
):
    role=db.query(User).filter(User.role=="Admin").first()
    if  current_user.role!="Admin":
        raise HTTPException(status_code=400,detail="access denined")
    
    product=db.query(Product).filter(Product.id==product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="product not found")
    db.delete(product)
    db.commit()
    return {"message":f"product'{product.name}' deleted"}

    