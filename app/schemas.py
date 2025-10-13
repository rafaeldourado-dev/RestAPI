from pydantic import BaseModel, EmailStr

class UserBase(BaseModel):
    user_name: str
    email: EmailStr

class CreateUser(UserBase):
    password: str

class User(UserBase):
    id = int

    class Config:
        from_attributes = True