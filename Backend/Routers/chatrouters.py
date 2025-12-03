from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from Schemas.schema import RequestPrompt, ResponsePrompt
from Databases.database import get_db
from Services import chatservices

router = APIRouter(prefix="/chat")

@router.post("/start_session")
async def start_session(user_id: str, db: Session = Depends(get_db)):
    return await chatservices.start_new_session(db, user_id)

@router.post('/{session_id}', response_model=ResponsePrompt)
async def chats(session_id: str, input: RequestPrompt, db: Session = Depends(get_db)):
    return await chatservices.process_chats(input, session_id, db)

@router.put("/update_conv/{conversation_id}", response_model=ResponsePrompt)
async def update_conv(conversation_id: str, input: RequestPrompt, db: Session = Depends(get_db)):
    return await chatservices.update_chats(conversation_id, input, db)

@router.get("/history/{conversation_id}", response_model=ResponsePrompt)
async def conv_history(conversation_id: str, db: Session = Depends(get_db)):
    return await chatservices.history(conversation_id, db)

@router.delete("/delete_session/{session_id}")
async def deleteSession(session_id: str, db: Session = Depends(get_db)):
    return await chatservices.delete_session(session_id, db)

@router.delete("/delete_conv/{conversation_id}")
async def deleteConv(conversation_id: str, db: Session = Depends(get_db)):
    return await chatservices.delete_conv(conversation_id, db)
