from models import ChatHistory
from sqlalchemy.orm import Session
from dtos.chatbot_dtos import ChatMessageDTO, ChatHistoryDTO
from datetime import datetime

class ChatbotService:
    def __init__(self, db_session: Session):
        self.db = db_session

    def save_message(self, chat_dto: ChatMessageDTO):
        msg = ChatHistory(
            FarmerRegistrationId=chat_dto.FarmerRegistrationId,
            topic=chat_dto.topic,
            message=chat_dto.message,
            sender=chat_dto.sender,
            message_type=chat_dto.message_type,
            metadata=chat_dto.metadata,
            created_at=chat_dto.timestamp or datetime.utcnow(),
            synced=False
        )
        self.db.add(msg)
        self.db.commit()
        self.db.refresh(msg)
        return msg

    def get_chat_history(self, farmer_id: int) -> ChatHistoryDTO:
        chats = (
            self.db.query(ChatHistory)
            .filter(ChatHistory.FarmerRegistrationId == farmer_id)
            .order_by(ChatHistory.created_at.asc())
            .all()
        )
        messages = [
            ChatMessageDTO(
                FarmerRegistrationId=c.FarmerRegistrationId,
                topic=c.topic,
                message=c.message,
                sender=c.sender,
                message_type=c.message_type,
                metadata=c.metadata,
                timestamp=c.created_at
            ) for c in chats
        ]
        return ChatHistoryDTO(messages=messages)
