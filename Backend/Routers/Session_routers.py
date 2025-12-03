from fastapi import APIRouter, Depends
from Schemas.schema import UsersData
from sqlalchemy.orm import Session
from Databases.database import get_db
from Services.Session_services import start_session

router = APIRouter(prefix="/session")

@router.post("/id")
def create_session(user: UsersData, db: Session = Depends(get_db)):
    return start_session(user, db)

@router.get("/History")
async def get_history(session_id: str, db: Session = Depends(get_db)):
    from Services.Session_services import history
    return history(session_id, db)

@router.delete("/delete")
async def delete_session(session_id: str, db: Session = Depends(get_db)):
    from Services.Session_services import delete_session
    return delete_session(session_id, db)
