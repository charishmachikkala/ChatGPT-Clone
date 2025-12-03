from fastapi import HTTPException,Depends
from sqlalchemy.orm import Session
from Schemas.schema import UsersData
from Models.model import Users

def Create_user(user:UsersData,db:Session):
    #user_id = str(uuid.uuid4())
    new_user = Users(
        name = user.name,
        password = user.password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message":"User created"}

def Delete_user(user_id:str,db:Session):
    delete_user = db.query(Users).filter(Users.user_id == user_id).first()
    if not delete_user:
        raise HTTPException(status_code=204,detail="No user found")
    db.delete(delete_user)
    db.commit()
    return {"message":"User deleted successfully"}
