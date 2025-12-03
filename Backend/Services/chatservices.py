from geminiModel import chat_model
from Schemas.schema import RequestPrompt, ResponsePrompt
from fastapi import HTTPException
from sqlalchemy.orm import Session
from Models.model import Sessions, Conversations
from utils.uuid_generator import generate_uuid

async def start_new_session(db: Session, user_id: str):
    new_session = Sessions(user_id=user_id)
    db.add(new_session)
    db.commit()
    db.refresh(new_session)
    return {"session_id": new_session.session_id}

async def process_chats(input: RequestPrompt, session_id: str, db: Session):
    session = db.query(Sessions).filter(Sessions.session_id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    conv_id = generate_uuid()
    bot_response = chat_model(input.input)

    new_conv = Conversations(
        conv_id=conv_id,
        session_id=session_id,
        user_prompt=input.input,
        bot_prompt=bot_response
    )
    db.add(new_conv)
    db.commit()
    db.refresh(new_conv)

    return ResponsePrompt(
        user_prompt=new_conv.user_prompt,
        bot_prompt=new_conv.bot_prompt
    )

async def history(conv_id: str, db: Session):
    conv = db.query(Conversations).filter(Conversations.conv_id == conv_id).first()
    if not conv:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return {"user_prompt": conv.user_prompt, "bot_prompt": conv.bot_prompt}

async def update_chats(conv_id: str, input: RequestPrompt, db: Session):
    old_conv = db.query(Conversations).filter(Conversations.conv_id == conv_id).first()
    if not old_conv:
        raise HTTPException(status_code=404, detail="Conversation not found")

    bot_response = chat_model(input.input)
    new_conv = Conversations(
        conv_id=generate_uuid(),
        session_id=old_conv.session_id,
        user_prompt=input.input,
        bot_prompt=bot_response
    )
    db.add(new_conv)
    db.commit()
    db.refresh(new_conv)

    return {"user_prompt": new_conv.user_prompt, "bot_prompt": new_conv.bot_prompt}

async def delete_conv(conv_id: str, db: Session):
    conv = db.query(Conversations).filter(Conversations.conv_id == conv_id).first()
    if not conv:
        raise HTTPException(status_code=404, detail="Conversation not found")
    db.delete(conv)
    db.commit()
    return {"message": "Conversation deleted"}

async def delete_session(session_id: str, db: Session):
    session = db.query(Sessions).filter(Sessions.session_id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    db.delete(session)
    db.commit()
    return {"message": "Session deleted"}
