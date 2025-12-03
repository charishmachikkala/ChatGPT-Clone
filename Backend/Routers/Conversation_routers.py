from fastapi import APIRouter, HTTPException, Depends
from Schemas.schema import RequestPrompt, ResponsePrompt
from sqlalchemy.orm import Session
from Databases.database import get_db
from Services.Conv_services import start_conversation,update_conversation,get_history,get_all_conversations
router = APIRouter(prefix='/conversation')

router = APIRouter(prefix="/conversation")

@router.post("/start/{session_id}", response_model=ResponsePrompt)
def start_conv(session_id: str, input: RequestPrompt, db: Session = Depends(get_db)):
    return start_conversation(session_id, db, input.input)

@router.put("/update/{conv_id}", response_model=ResponsePrompt)
def update_conv(conv_id: str, input: RequestPrompt, db: Session = Depends(get_db)):
    return update_conversation(conv_id, db, input.input)

@router.get("/history/{conv_id}")
def conv_history(conv_id: str, db: Session = Depends(get_db)):
    return get_history(conv_id, db)

@router.delete("/delete/{conv_id}")
async def DeleteConv(conv_id: str, db: Session = Depends(get_db)):
    return delete_conv(conv_id, db)

@router.get("/session/{session_id}/all")
def session_conversations(session_id: str, db: Session = Depends(get_db)):
        return get_all_conversations(session_id, db)

