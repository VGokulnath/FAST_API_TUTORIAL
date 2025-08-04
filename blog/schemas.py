from pydantic import BaseModel,ConfigDict
class Blog(BaseModel):
    title :str
    body :str

class ShowBlog(BaseModel):
    title:str

    class Config():
        orm_mode = True

class User(BaseModel):
    name:str
    password:str
    email:str
    class Config:
        orm_mode = True


class Login(BaseModel):
    username:str
    password:str
    model_config = ConfigDict(from_attributes=True)

class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: str | None = None