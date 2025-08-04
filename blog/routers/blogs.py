from typing import List
from fastapi import FastAPI,Depends, status, Response,APIRouter,HTTPException,status
from ..import schemas,models
from ..database import engine,SessionLocal,get_db
from sqlalchemy.orm import Session 
from ..import oauth2

router = APIRouter()

@router.post('/blog',status_code=status.HTTP_201_CREATED,tags = ['BLOGS'])
def create(request:schemas.Blog,db:Session = Depends(get_db)):
    new_blog = models.Blog(title=request.title,body=request.body)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

@router.get('/blog',response_model=List[schemas.ShowBlog],tags = ['BLOGS'])
def all(db:Session = Depends(get_db),get_current_user:schemas.User = Depends(oauth2.get_current_user)):
    blogs = db.query(models.Blog).all()
    return blogs

@router.get('/blog/{id}',status_code=200,response_model = schemas.ShowBlog,tags = ['BLOGS'])
def get_byid(id,response:Response,db:Session = Depends(get_db)):
    blogs_by_id = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blogs_by_id:
        response.status_code = status.HTTP_404_NOT_FOUND
        return {'detail':f'Blog with id {id} is not available'}
    return blogs_by_id


@router.delete('/blog/{id}',tags = ['BLOGS'])
def destroy(id,db:Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id==id)
    if not blog.first():
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,detail=f"{id}is not found")
    blog.delete(synchronize_session=False)
    db.commit()
    return 'done'

@router.put('/blog/{id}',tags = ['BLOGS'])
def update(id,request:schemas.Blog,db:Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id==id)
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail = f'{id} is not found')
    blog.update(request.dict())
    db.commit()
    return 'Updated'