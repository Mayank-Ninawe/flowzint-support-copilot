from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Ticket(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    customer_name: str
    channel: str
    language: str = "en"
    status: str = "open"
    transcript: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Analysis(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    ticket_id: int = Field(foreign_key="ticket.id")
    issue: str = ""
    sentiment: str = ""
    resolution: str = ""
    next_steps: str = ""
    compliance_flags: str = ""
    suggested_replies: str = ""
    created_at: datetime = Field(default_factory=datetime.utcnow)