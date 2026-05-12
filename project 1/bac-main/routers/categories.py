from fastapi import APIRouter,HTTPException,Depends
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from models.category import Category
from models.user import User
from schemas.category import Createcategory
from dependencies import get_current_user
router=APIRouter()

@router.get("/category")
def get_categories(
    db:Session=Depends(get_db),
    current_user=Depends(get_current_user)
):
    return db.query(Category).all()

@router.post("/categories",response_model=Createcategory)
def add_categories(
    data:Createcategory,
    category_name=str,
    
    db:Session=Depends(get_db),
    current_user=Depends(get_current_user)
):
    role = db.query(User).filter(User.role == "Admin").first()
    if  current_user.role!="Admin":
        categorys= db.query(Category).filter(Category.name== category_name).first()

        if categorys:
            raise HTTPException(status_code=400, detail="CATEGORY ALREADY EXISTS")
        new_category=Category(**data.dict())
        db.add(new_category)
        db.commit()
        db.refresh(new_category)
        return new_category
    
    raise HTTPException(status_code=400, detail= "access denied")
     
    
@router.put("/category/{id}")
def update_category(
    data: Createcategory,
    category_id=int,
    db:Session=Depends(get_db),
    current_user=Depends(get_current_user)
):
    role=db.query(User).filter(User.role=="Admin").first()
    if  current_user.role!="Admin":
        category=db.query(Category).filter(Category.id==category_id).first()
        if not category:
            raise HTTPException(status_code=404, detail="category not found")
        category.name= data.name
        
        category.description=data.description
        db.commit()
        db.refresh(category)
        return {"updated successfully":f"successfully updated"}
@router.delete("/category/{id}")
def delete_category(
    category_id=int,
    db:Session=Depends(get_db),
    current_user=Depends(get_current_user)
):
    role=db.query(User).filter(User.role=="Admin").first()
    if  current_user.role!="Admin":
        category=db.query(Category).filter(Category.id==category_id).first()
        if not category:
            raise HTTPException(status_code=404, detail="category not found")
        db.delete(category)
        db.commit()
       
        return {"deleted successfully":f"successfully deleted{category}"}
            
                