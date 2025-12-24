from pydantic import BaseModel,ConfigDict,EmailStr
from typing import List,Optional,Union
from sqlmodel import JSON,SQLModel,Field,Column
from datetime import datetime
class Instruction(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email_executor: Optional[EmailStr] = None
    name:str
    date: Optional[str]=None
    URL:str
    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        json_schema_extra={
            "example": {
                "email_executor": None,  # Убрал кавычки - это числа, а не стро\
                "date": None,
                "name": "Важно!!!",
                "URL": "C:/Важно!!!"
            }
        }
    )


class InstructionUpdate(SQLModel, table=False):
    id: Optional[int] = Field(default=None, primary_key=True)
    email_executor: Optional[EmailStr] = None
    name: Optional[str]
    date: Optional[str] = None
    URL: Optional[str]
    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        json_schema_extra={
            "example": {
                "email_executor": None,  # Убрал кавычки - это числа, а не стро\
                "date": None,
                "name": "Важно!!!",
                "URL": "C:/Важно!!!"
            }
        }
    )
