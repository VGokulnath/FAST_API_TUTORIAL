from typing import List
from fastapi import FastAPI,Depends, status, Response,APIRouter
from ..import schemas,models
from ..database import engine,SessionLocal,get_db
from sqlalchemy.orm import Session 
from passlib.context import CryptContext
from ..hashing import Hash

router = APIRouter(
    tags = ['Users']
)

@router.post('/user')
def create_user(request:schemas.User,db:Session = Depends(get_db)):
    hashed_pswd = Hash.bcrypt(request.password)
    new_user = models.Users(name=request.name,email=request.email,password=hashed_pswd)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get('/user')
def show_user(db:Session = Depends(get_db)):
    users_all = db.query(models.Users).all()
    return users_all