from fastapi import APIRouter, HTTPException, status,Depends,Response,Cookie
from models.users import User, UserSignIn,NewUser,UserUpdate
from database.connection import get_session
import json
user_router = APIRouter(
    tags=["User"]
)
AuthedUs = {}
@user_router.post("/signup")
async def sign_user_up(data:User,session = Depends(get_session)) -> dict:
    try:
        session.add(data)
        session.commit()
        session.refresh(data)
    except:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Почта занята"
        )
    return {
        "message": "User successfully registered!"
    }
@user_router.post("/signin")
async def sign_user_in(r_user: UserSignIn, response: Response, session = Depends(get_session)) -> dict:
    print(r_user.email)
    user = session.get(User, r_user.email)
    print(user)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User does not exist")
    if user.password!=r_user.password:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Wrong credentials passed."
        )
    response.set_cookie(key="User", value=json.dumps({"email":user.email,"role":user.role,"otdel":user.otdel}))

    return {
        "message": "User signed in successfully"
    }

@user_router.get("/{email}", response_model=User)
async def retrieve_user(email: str,user_cookie: str = Cookie(None, alias="User"),session = Depends(get_session)) -> User:
    if not user_cookie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Вы не вошли в учётную запись"
        )
    self_user = json.loads(user_cookie)
    GetUser = session.get(User,email)
    if GetUser.email != self_user['email'] and self_user['role'] == 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Вы не можете получить информацию не о себе."
                            )
    if GetUser.otdel != self_user['otdel'] and self_user['role'] == 1:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Вы не можете получить информацию не о соотрудниках не своего отдела."
                            )

    if GetUser:
        return GetUser
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Event with supplied ID does not exist"
                        )
@user_router.delete("/{email}")
async def delete_user(email: str,session = Depends(get_session),user_cookie: str = Cookie(None, alias="User")) -> dict:
    user_get = session.get(User,email)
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
    if user_get:
        session.delete(user_get)
        session.commit()
        return {"message":"User deleted successfully"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="User with supplied ID does not exist"
    )
@user_router.put("/{email}", response_model=User)
async def update_user(email: str, new_data:UserUpdate,user_cookie: str = Cookie(None, alias="User"), session = Depends(get_session)) -> User:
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
    user_get = session.get(User,email)
    if user_get:
        event_data = new_data.dict(exclude_unset=True)
        for key, value in event_data.items():
            setattr(user_get,key,value)
            session.add(user_get)
            session.commit()
            session.refresh(user_get)
        return user_get
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Такого пользователя нет"
        )

@user_router.post("/exit")
async def sign_user_in(response: Response,):
    response.delete_cookie(key="User")
    return {
        "message": "Вы вышли из аккаунта"
    }

