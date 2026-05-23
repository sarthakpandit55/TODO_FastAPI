from pydantic import BaseModel


class CreateUser(BaseModel):
    user_email:str
    password:str

class LoginUser(BaseModel):
    user_email:str
    password:str

class Token(BaseModel):
    access_token:str
    token_type:str