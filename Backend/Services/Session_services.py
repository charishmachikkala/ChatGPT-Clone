from Schemas.schema import UsersData
from Models.model import Users, Sessions, Conversations
from fastapi import HTTPException
from sqlalchemy.orm import Session

def start_session(user_data: UsersData, db: Session):
    user = db.query(Users).filter(
        Users.name == user_data.name,
        Users.password == user_data.password
    ).first()
    if not user:
        raise HTTPException(status_code=403, detail="Invalid credentials")
    
    new_session = Sessions(user_id=user.user_id)
    db.add(new_session)
    db.commit()
    db.refresh(new_session)
    return {"session_id": new_session.session_id}

def history(session_id: str, db: Session):
    conv_history = db.query(Conversations).filter(Conversations.session_id == session_id).all()
    return [
        {"user_prompt": c.user_prompt, "bot_prompt": c.bot_prompt}
        for c in conv_history
    ]

def delete_session(session_id: str, db: Session):
    session_to_delete = db.query(Sessions).filter(Sessions.session_id == session_id).first()
    if not session_to_delete:
        raise HTTPException(status_code=404, detail="Session not found")
    db.delete(session_to_delete)
    db.commit()
    return {"message": "Deleted session successfully"}
