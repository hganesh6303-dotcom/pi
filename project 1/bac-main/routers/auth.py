from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel

from database import get_db
from models.user import User
from utils.hashing import hash_passwowrd, verify_password
from utils.jwt import create_access_token

router = APIRouter()

class Usercreate(BaseModel):
    username: str
    password: str
    role: str
class Token(BaseModel):
    access_token: str
    token_type : str
@router.post("/ register", status_code=201)
def user_register(user: Usercreate, db: Session=Depends(get_db)):
    existing= db.query(User).filter(User.username == user.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="username already exists")
    new_user=User(
        username=user.username,
        hashed_password=hash_passwowrd(user.password)
    )
    db.add(new_user)
    db.commit()

    return {"message": f"account is created successfully for "}

@router.post("/login",response_model=Token)
def login_user(user:Usercreate,db: Session=Depends(get_db)):
    found=db.query(User).filter(User.username==user.username).first()
    if not found or  not verify_password(user.password,found.hashed_password) :
        raise HTTPException(status_code=401,detail="invalid credentials")
    
    return {
        "access_token":create_access_token(found.username),
        "token_type":"bearer"
    }
