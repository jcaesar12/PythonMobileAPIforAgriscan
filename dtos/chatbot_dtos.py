from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class ChatMessageDTO(BaseModel):
    FarmerRegistrationId: int
    topic: Optional[str]
    message: str
    sender: str  # 'Farmer' or 'Bot'
    message_type: str = "Text"
    metadata: Optional[str] = None
    timestamp: Optional[datetime]

class ChatHistoryDTO(BaseModel):
    messages: List[ChatMessageDTO]
