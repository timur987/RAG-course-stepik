from typing import Literal
from pydantic import BaseModel, Field

class InputMessage(BaseModel):
    role: Literal["system", "user", "assistant"] = Field(description="Роль")
    content: str = Field(description="Текст сообщения")
