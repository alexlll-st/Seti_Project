from fastapi import APIRouter, Body, HTTPException,Depends,status, Request,Cookie
import json
import datetime
from models.events import Event, EventUpdate,EventPruf
from database.connection import get_session
from sqlmodel import select
from beanie import PydanticObjectId
from database.connection import get_session
from models.events import Event,EventUpdate
from typing import List
from routes.users import AuthedUs

event_router = APIRouter(
    tags=["Events"]
)
events = []
@event_router.get("/", response_model=List[Event])
async def retrieve_all_events(session = Depends(get_session),user_cookie: str = Cookie(None, alias="User")) -> List[Event]:
    print(user_cookie)
    if user_cookie:
        self_user = json.loads(user_cookie)
        if self_user['role'] != 2:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Ваша роль не менеджер"
            )
        statement = select(Event)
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
@event_router.get("/notpruf", response_model=List[Event])
async def retrieve_notpruf_events(session = Depends(get_session),user_cookie: str = Cookie(None, alias="User")) -> List[Event]:
    print(user_cookie)
    if not user_cookie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Вы не вошли в учётную запись"
        )
    self_user = json.loads(user_cookie)
    if self_user['role'] != 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ваша роль не начальник цеха"
        )
    statement = select(Event).where(Event.proof == None,Event.otdel == self_user["otdel"])
    #events = session.exec(statement).all()
    events = session.exec(statement).all()
    print(self_user)
    return events

@event_router.get("/us/{email}", response_model=List[Event])
async def retrieve_events_user(email:str, session = Depends(get_session),user_cookie: str = Cookie(None, alias="User")) -> List[Event]:
    print(user_cookie)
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
    statement = select(Event).where(Event.email_executor == email)
    #events = session.exec(statement).all()
    events = session.exec(statement).all()
    print(self_user)
    return events
@event_router.get("/typ/{TypeWork}", response_model=List[Event])
async def retrieve_events_scope_of_work(TypeWork:int, session = Depends(get_session),user_cookie: str = Cookie(None, alias="User")) -> List[Event]:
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
    statement = select(Event).where(Event.id_type_of_work == TypeWork)
    #events = session.exec(statement).all()
    events = session.exec(statement).all()
    return events
@event_router.get("/us/{email}", response_model=List[Event])
async def retrieve_notpruf_events(email:str, session = Depends(get_session),user_cookie: str = Cookie(None, alias="User")) -> List[Event]:
    print(user_cookie)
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
    statement = select(Event).where(Event.email_executor == email)
    #events = session.exec(statement).all()
    events = session.exec(statement).all()
    print(self_user)
    return events


@event_router.get("/event/{id}", response_model=Event)
async def retrieve_event(id: int,user_cookie: str = Cookie(None, alias="User"),session = Depends(get_session)) -> Event:
    if not user_cookie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Вы не вошли в учётную запись"
        )
    self_user = json.loads(user_cookie)
    if self_user['role'] != 2 or self_user['role'] != 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ваша роль не менеджер"
        )

    event = session.get(Event,id)
    if event:
        return event

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Event with supplied ID does not exist"
                        )
@event_router.post("/new")
async def create_event(new_event:Event,user_cookie: str = Cookie(None, alias="User"),session = Depends(get_session)) -> dict:
    if not user_cookie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Вы не вошли в учётную запись"
        )
    self_user = json.loads(user_cookie)
    if self_user['role'] != 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ваша роль не рабочий"
        )
    new_event.email_executor = self_user["email"]
    new_event.email_reviewer = None
    new_event.otdel = self_user["otdel"]
    new_event.date = str(datetime.date.today())
    session.add(new_event)
    session.commit()
    session.refresh(new_event)
    return {
    "message": "Event created successfully"
    }
@event_router.put("/{id}", response_model=Event)
async def update_event(id: int, new_data:EventUpdate,user_cookie: str = Cookie(None, alias="User"), session = Depends(get_session)) -> Event:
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
    event = session.get(Event,id)
    if event:
        event_data = new_data.dict(exclude_unset=True)
        for key, value in event_data.items():
            setattr(event,key,value)
            session.add(event)
            session.commit()
            session.refresh(event)
            return event
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event with supplied ID does not exist")
@event_router.put("/pruf/{id}", response_model=Event)
async def pruf_event(id: int, new_data:EventPruf,user_cookie: str = Cookie(None, alias="User"), session = Depends(get_session)) -> Event:
    if not user_cookie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Вы не вошли в учётную запись"
        )
    self_user = json.loads(user_cookie)
    if self_user["role"] != 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Вы не начальник цеха"
        )

    event = session.get(Event,id)
    if event.otdel != self_user["otdel"]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Работник не принадлежит вашему отделу"
        )
    if event:
        new_data.email_reviewer = self_user["email"]
        event_data = new_data.dict(exclude_unset=True)
        for key, value in event_data.items():
            setattr(event,key,value)
            session.add(event)
            session.commit()
            session.refresh(event)
        return event
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Такого события не существует")


@event_router.delete("/{id}")
async def delete_event(id: int,session = Depends(get_session),user_cookie: str = Cookie(None, alias="User")) -> dict:
    event = session.get(Event,id)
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
    if event:
        session.delete(event)
        session.commit()
        return {"message":"Event deleted successfully"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Event with supplied ID does not exist"
    )
'''@event_router.delete("/")
async def delete_all_events() -> dict:
    events.clear()
    return {"message": "Events deleted successfully"}
    '''


