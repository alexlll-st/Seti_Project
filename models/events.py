from pydantic import BaseModel,ConfigDict,EmailStr
from typing import List,Optional,Union
from sqlmodel import JSON,SQLModel,Field,Column
from datetime import datetime
class Event(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email_executor: EmailStr
    email_reviewer: Optional[EmailStr]
    date: Optional[str] = None
    id_type_of_work: int
    #tags: List[str] = Field(sa_column=Column(JSON))
    scope_of_work:int
    proof: Optional[int]
    otdel: Optional[int]
    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        json_schema_extra={
            "example": {
                "email_executor": None,  # Убрал кавычки - это числа, а не строки
                "email_reviewer": None,
                "id_type_of_work": 2,
                "scope_of_work": 10,
                "proof":None,
                "otdel": None
            }
        }
    )
class EventPruf(SQLModel, table=False):

    email_reviewer: Optional[EmailStr] = None
    proof: Optional[int] = None
    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        json_schema_extra={
            "example": {
                "email_reviewer": None,
                "proof": 1
            }
        }
    )

class EventUpdate(SQLModel, table=False):
    id: Optional[int] = Field(default=None, primary_key=True)
    email_executor: Optional[EmailStr]
    email_reviewer: Optional[EmailStr]
    date: Optional[str] = None
    id_type_of_work: Optional[int]
    scope_of_work:Optional[int]
    proof: Optional[int]
    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        json_schema_extra={
            "example": {
                "email_executor": None,
                "email_reviewer": None,
                "date": None,
                "id_type_of_work": 2,
                "scope_of_work": 10,
                "proof": None
            }
        }
    )
class Up(SQLModel):
    title: Optional[str]
    image: Optional[str]
    description: Optional[str]
    tags:Optional[List[str]]
    location:Optional[str]
    class Config:
        schema_extra = {
            "example":{
                "title":"FastAPI Book Launch",
                "image": "https: //linktomyimage.com/image.png",
                "description": "We will be discussingthe contents of the FastAPI book in this event. Ensure to come with yourown copy to win gifts!",
                "tags": ["python", "fastapi","book","launch"],
                "location":"Goodle Meet"
            }
        }
class Type_of_work(SQLModel, table=True):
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