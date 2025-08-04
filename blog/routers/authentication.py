from fastapi import FastAPI,APIRouter,Depends,HTTPException,status
from fastapi.security import OAuth2PasswordRequestForm
from ..import schemas,database,models
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from ..hashing import Hash
from .import token


router = APIRouter(
    tags = ['Authentication']
)

@router.post('/login')
def login(request:OAuth2PasswordRequestForm = Depends(),db : Session=Depends(database.get_db)):
    user = db.query(models.Users).filter(models.Users.email == request.username).first() 
    if not user:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,detail="Invalid Credentials")
    if not Hash.verify(request.password,user.password):
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,detail="Invalid pswd")

    access_token = token.create_access_token(
        data={"sub": user.email}
    )
    return {"access_token":access_token, "token_type":"bearer"}