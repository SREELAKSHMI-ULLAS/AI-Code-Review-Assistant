from pydantic import BaseModel, Field
from typing import Literal

class ReviewRequest(BaseModel):
    code: str = Field(..., min_length=1, max_length=50000)
    filename: str = Field(default="submitted_code.py", max_length=200)
    use_ai: bool = True

class Finding(BaseModel):
    tool: str
    severity: Literal["critical", "high", "medium", "low", "info"]
    title: str
    message: str
    line: int | None = None
    suggestion: str = ""

class ReviewResponse(BaseModel):
    filename: str
    language: str
    summary: str
    score: int
    findings: list[Finding]
    ai_review: str | None = None
    ai_enabled: bool = False
