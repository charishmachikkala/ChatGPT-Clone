from Services.User_services import Create_user,Delete_user
from fastapi import APIRouter,Depends
from Schemas.schema import UsersData
from Databases.database import get_db
from sqlalchemy.orm import Session

router = APIRouter(prefix='/users')

@router.post('/add')
async def Adduser(user:UsersData,db:Session=Depends(get_db)):
    return Create_user(user,db)

@router.delete('/delete{user_id}')
async def DeleteUser(user_id:str,db:Session=Depends(get_db)):
    return Delete_user(user_id,db)
