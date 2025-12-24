import uvicorn
from fastapi import FastAPI
from routes.users import user_router
from routes.events import event_router
from routes.instruction import instruction_router
from database.connection import conn
from fastapi.responses import RedirectResponse

app = FastAPI()
# Register routes
app.include_router(user_router, prefix="/user")
app.include_router(event_router, prefix="/event")
app.include_router(instruction_router, prefix="/instruction")
@app.on_event("startup")
def on_startup():
    conn()
@app.get("/")
async def home():
    return RedirectResponse(url="/event/")
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8080,reload=True)
