from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from dtos.chatbot_dtos import ChatMessageDTO, ChatHistoryDTO
from services.chatbot_service import ChatbotService
from database import get_db  # Your DB session provider

router = APIRouter(prefix="/chatbot", tags=["Chatbot"])

@router.post("/send", response_model=ChatMessageDTO)
def send_message(chat: ChatMessageDTO, db: Session = Depends(get_db)):
    service = ChatbotService(db)
    saved_message = service.save_message(chat)
    return ChatMessageDTO(
        FarmerRegistrationId=saved_message.FarmerRegistrationId,
        topic=saved_message.topic,
        message=saved_message.message,
        sender=saved_message.sender,
        message_type=saved_message.message_type,
        metadata=saved_message.metadata,
        timestamp=saved_message.created_at
    )

@router.get("/history/{farmer_id}", response_model=ChatHistoryDTO)
def get_history(farmer_id: int, db: Session = Depends(get_db)):
    service = ChatbotService(db)
    return service.get_chat_history(farmer_id)
