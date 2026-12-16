from pydantic import BaseModel, Field
from typing import Literal
from app.models.github import SkippedFile

# =========================
# LLM Output Models
# =========================

class ReviewFinding(BaseModel):
    severity: Literal["critical", "high", "medium", "low"]
    title: str
    line: int | None = Field(default=None, ge=1)
    explanation: str
    suggested_fix: str | None = None


class FileReview(BaseModel):
    filename: str
    findings: list[ReviewFinding] = Field(
        description="All credible issues identified in the diff. "
                    "Return an empty list only if no issues are found."
    )

    notes: str = Field(
        min_length=10,
        description="Briefly describe what was inspected, "
                    "the review conclusion and any limitations."
    )


class AgentReview(BaseModel):
    agent_name: str
    reviews: list[FileReview] = Field(default_factory=list)


# =========================
# Final Report Model
# =========================


class ReviewReport(BaseModel):
    repository: str
    pr_number: int
    title: str

    total_files: int
    reviewed_files: int
    skipped_files: list[SkippedFile]

    total_findings: int
    agent_reviews: list[AgentReview]