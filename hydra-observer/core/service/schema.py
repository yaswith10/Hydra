from pydantic import BaseModel
from typing import Literal

class AnalysisResult(BaseModel):
    status: Literal["HEALTHY", "WARNING", "CRITICAL", "UNKNOWN"]
    problem: str | None
    evidence: list[str]
    possible_causes: list[str]
    recommendations: list[str]