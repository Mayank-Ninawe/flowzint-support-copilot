from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class TicketRead(BaseModel):
    id: int
    customer_name: str
    channel: str
    language: str
    status: str
    transcript: str
    created_at: datetime

class SummaryRequest(BaseModel):
    transcript: str
    ticket_id: Optional[int] = None

class SummaryResponse(BaseModel):
    issue: str
    sentiment: str
    resolution: str
    next_steps: str

class ComplianceItem(BaseModel):
    check: str
    passed: bool
    note: str

class ComplianceResponse(BaseModel):
    items: List[ComplianceItem]

class ComplianceRequest(BaseModel):
    transcript: str
    summary: Optional[str] = ""

class ReplyRequest(BaseModel):
    transcript: str
    summary: Optional[str] = ""

class ReplySuggestionsResponse(BaseModel):
    suggestions: List[str]