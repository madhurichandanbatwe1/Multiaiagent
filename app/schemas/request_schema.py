from typing import List, Literal
from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str


class RequestState(BaseModel):
    conversation_id: str
    model_name: str
    system_prompt: str
    messages: List[ChatMessage] = Field(min_length=1)
    allow_search: bool = False