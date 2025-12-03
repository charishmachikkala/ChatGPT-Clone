from Schemas.schema import RequestPrompt, ResponsePrompt
from sqlalchemy.orm import Session
from geminiModel import chat_model
from Models.model import Sessions, Conversations
from utils.uuid_generator import generate_uuid
from fastapi import HTTPException

def start_conversation(session_id: str, db: Session, input: str = ""):
    bot_output = chat_model(input)
    conv = Conversations(
        conv_id=generate_uuid(),
        session_id=session_id,
        user_prompt=input,
        bot_prompt=bot_output
    )
    db.add(conv)
    db.commit()
    db.refresh(conv)
    return ResponsePrompt(
        conv_id=conv.conv_id,
        user_prompt=conv.user_prompt,
        bot_prompt=conv.bot_prompt
    )

def update_conversation(conv_id: str, db: Session, user_input: str):
    old_conv = db.query(Conversations).filter(Conversations.conv_id == conv_id).first()
    if not old_conv:
        raise HTTPException(status_code=404, detail="Conversation not found")

    bot_output = chat_model(user_input)
    new_conv = Conversations(
        conv_id=generate_uuid(),
        session_id=old_conv.session_id,
        user_prompt=user_input,
        bot_prompt=bot_output
    )
    db.add(new_conv)
    db.commit()
    db.refresh(new_conv)
    return ResponsePrompt(
        conv_id=new_conv.conv_id,
        user_prompt=new_conv.user_prompt,
        bot_prompt=new_conv.bot_prompt
    )

def get_history(conv_id: str, db: Session):
    conv = db.query(Conversations).filter(Conversations.conv_id == conv_id).all()
    return [{"user_prompt": c.user_prompt, "bot_prompt": c.bot_prompt, "conv_id": c.conv_id} for c in conv]

def get_all_conversations(session_id: str, db: Session):
    convs = db.query(Conversations).filter(Conversations.session_id == session_id).all()
    return [
        {
            "conv_id": c.conv_id,
            "user_prompt": c.user_prompt,
            "bot_prompt": c.bot_prompt
        }
        for c in convs
    ]

