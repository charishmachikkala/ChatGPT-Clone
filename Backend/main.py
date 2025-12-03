from fastapi import FastAPI
from Routers import User_router,Session_routers,Conversation_routers
import uvicorn
from Databases.database import Base,engine,SessionLocal
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
origins = [
    "http://localhost:3000",  
    "http://localhost:5173",
     
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,    
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


Base.metadata.create_all(bind=engine)

app.include_router(User_router.router)
app.include_router(Session_routers.router)
app.include_router(Conversation_routers.router)

    
if __name__=="__main__":
    uvicorn.run("main:app",host="127.0.0.1",port=8001,reload=True)