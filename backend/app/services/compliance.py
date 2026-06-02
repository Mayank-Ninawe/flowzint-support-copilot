from app.schemas import ComplianceResponse, ComplianceItem

COMPLIANCE_CHECKS = [
    ("Refund policy mentioned", ["refund", "return", "money back", "reversal"]),
    ("Apology or empathy shown", ["sorry", "apologize", "understand", "inconvenience"]),
    ("Resolution offered", ["resolve", "fix", "help", "process", "arrange"]),
    ("Escalation offered if needed", ["escalate", "supervisor", "manager", "senior"]),
    ("Contact information provided", ["contact", "reach", "email", "call", "number"]),
]

async def run_compliance_checks(transcript: str, summary: str = "") -> ComplianceResponse:
    text = (transcript + " " + summary).lower()
    items = []
    for check_name, keywords in COMPLIANCE_CHECKS:
        passed = any(kw in text for kw in keywords)
        note = "Found in transcript." if passed else f"Missing: {', '.join(keywords[:2])} not detected."
        items.append(ComplianceItem(check=check_name, passed=passed, note=note))
    return ComplianceResponse(items=items)