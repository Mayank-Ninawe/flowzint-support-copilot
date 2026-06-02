from fastapi import APIRouter
from app.schemas import (
    SummaryRequest, SummaryResponse,
    ComplianceRequest, ComplianceResponse,
    ReplyRequest, ReplySuggestionsResponse
)
from app.services import llm_client, compliance

router = APIRouter()

@router.post("/summarize", response_model=SummaryResponse)
async def summarize(req: SummaryRequest):
    return await llm_client.generate_summary(req.transcript)

@router.post("/compliance", response_model=ComplianceResponse)
async def check_compliance(req: ComplianceRequest):
    return await compliance.run_compliance_checks(req.transcript, req.summary)

@router.post("/reply", response_model=ReplySuggestionsResponse)
async def suggest_reply(req: ReplyRequest):
    return await llm_client.suggest_replies(req.transcript, req.summary)