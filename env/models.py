from pydantic import BaseModel, Field
from typing import List, Optional, Any, Dict

class Observation(BaseModel):
    ticket_text: str
    conversation_history: List[str] = Field(default_factory=list)
    current_status: str
    last_action_error: bool = False

class Action(BaseModel):
    action_type: str
    content: str

class Reward(BaseModel):
    value: float
