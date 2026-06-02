from openai import AsyncOpenAI
from app.config import settings
from app.schemas import SummaryResponse, ReplySuggestionsResponse
import json

client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)

async def generate_summary(transcript: str) -> SummaryResponse:
    prompt = f"""You are a support QA assistant. Analyze this customer support transcript and return a JSON object with exactly these keys: issue, sentiment, resolution, next_steps.

Transcript:
{transcript}

Return only valid JSON, no explanation."""

    response = await client.chat.completions.create(
        model=settings.LLM_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=512,
        response_format={"type": "json_object"}
    )
    data = json.loads(response.choices[0].message.content)
    return SummaryResponse(**data)

async def suggest_replies(transcript: str, summary: str = "") -> ReplySuggestionsResponse:
    prompt = f"""You are a helpful support agent assistant. Based on this transcript, suggest 2 short, professional reply options the agent can send to the customer.

Transcript:
{transcript}

Return JSON with key "suggestions" containing a list of 2 reply strings."""

    response = await client.chat.completions.create(
        model=settings.LLM_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
        max_tokens=300,
        response_format={"type": "json_object"}
    )
    data = json.loads(response.choices[0].message.content)
    return ReplySuggestionsResponse(**data)