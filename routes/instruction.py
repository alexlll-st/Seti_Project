from fastapi import APIRouter, HTTPException, status,Depends,Response,Cookie
from models.instruction import Instruction, InstructionUpdate
from database.connection import get_session
from typing import List
from sqlmodel import select
import datetime
import json
instruction_router = APIRouter(
    tags=["Instruction"]
)
AuthedUs = {}


@instruction_router.get("/{id}", response_model=Instruction)
async def retrieve_instruction(id: int,user_cookie: str = Cookie(None, alias="User"),session = Depends(get_session)) -> Instruction:
    if not user_cookie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Вы не вошли в учётную запись"
        )
    self_user = json.loads(user_cookie)
    GetInstruction = session.get(Instruction,id)
    if GetInstruction:
        return GetInstruction
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Event with supplied ID does not exist"
                        )
@instruction_router.get("/", response_model=List[Instruction])
async def retrieve_all_instruction(session = Depends(get_session),user_cookie: str = Cookie(None, alias="User")) -> List[Instruction]:
    print(user_cookie)
    if user_cookie:
        self_user = json.loads(user_cookie)
        statement = select(Instruction)
        #events = session.exec(statement).all()
        events = session.exec(statement)
        events = events.all()
        print(events)
        return events

    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Вы не вошли в учётную запись"
        )
@instruction_router.delete("/{id}")
async def delete_instruction(id: int,session = Depends(get_session),user_cookie: str = Cookie(None, alias="User")) -> dict:
    instruction_get = session.get(Instruction,id)
    if not user_cookie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Вы не вошли в учётную запись"
        )

    self_user = json.loads(user_cookie)
    if self_user.role != 2:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Вы не менеджер"
        )
    instruction_get = session.get(Instruction, id)
    if instruction_get:
        session.delete(instruction_get)
        session.commit()
        return {"message":"User deleted successfully"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="User with supplied ID does not exist"
    )
@instruction_router.put("/{id}", response_model=Instruction)
async def update_instruction(id: int, new_data:InstructionUpdate,user_cookie: str = Cookie(None, alias="User"), session = Depends(get_session)) -> Instruction:
    if not user_cookie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Вы не вошли в учётную запись"
        )
    self_user = json.loads(user_cookie)
    if self_user["role"] != 2:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Вы не менеджер"
        )
    instruction_get = session.get(Instruction,id)
    if instruction_get:
        event_data = new_data.dict(exclude_unset=True)
        for key, value in event_data.items():
            setattr(instruction_get,key,value)
            session.add(instruction_get)
            session.commit()
            session.refresh(instruction_get)
        return instruction_get
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Такого пользователя нет"
        )
@instruction_router.post("/new")
async def create_instruction(new_instruction:Instruction,user_cookie: str = Cookie(None, alias="User"),session = Depends(get_session)) -> dict:
    if not user_cookie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Вы не вошли в учётную запись"
        )
    self_user = json.loads(user_cookie)
    if self_user['role'] != 2:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ваша роль не менеджер"
        )
    new_instruction.email_executor = self_user["email"]
    new_instruction.date = str(datetime.date.today())
    session.add(new_instruction)
    session.commit()
    session.refresh(new_instruction)
    return {
    "message": "Event created successfully"
    }


