from pydantic import BaseModel, EmailStr,ConfigDict
from beanie import Document
from typing import Optional, List
from models.events import Event
from sqlmodel import JSON,SQLModel,Field,Column
class User(SQLModel, table=True):
    #id: Optional[int]
    email: EmailStr = Field(default=None, primary_key=True)
    password: str
    role: int
    otdel: Optional[int] = None
    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        json_schema_extra={
            "example": {
                "email": "asd@example.ru",  # Убрал кавычки - это числа, а не строки
                "password": "123",
                "role": 0,
                "otdel": 1
            }
        }
    )
class NewUser(User):
    pass
class UserUpdate(SQLModel, table=False):
    #id: Optional[int]
    email: EmailStr = Field(default=None, primary_key=True)
    password: Optional[str]
    role: Optional[int]
    otdel: Optional[int]
    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        json_schema_extra={
            "example": {
                "email": "asd@example.ru",  # Убрал кавычки - это числа, а не строки
                "password": "123",
                "role": 0,
                "otdel": 1
            }
        }
    )
class UserSignIn(SQLModel):
    email: EmailStr
    password: str
    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        json_schema_extra={
            "example": {
                "email": "asd@example.ru",  # Убрал кавычки - это числа, а не строки
                "password": "123"
            }
        }
    )
class Role(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name_role: str
    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        json_schema_extra={
            "example": {
                "name": "123"
            }
        }
    )