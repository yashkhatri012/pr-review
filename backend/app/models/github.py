from pydantic import BaseModel, Field
from typing import Literal



class ChangedFile(BaseModel):
    filename: str
    status: str
    patch: str
    additions: int
    deletions: int


class PullRequest(BaseModel):
    owner: str
    repo: str
    number: int
    title: str
    description: str
    base_branch: str
    head_branch: str
    base_sha: str
    head_sha: str
    files: list[ChangedFile]


class ReviewableFile(BaseModel):
    filename: str
    status: str
    patch: str
    additions: int
    deletions: int


class SkippedFile(BaseModel):
    filename: str
   

class PreparedPullRequest(BaseModel):
    owner: str
    repo: str
    number: int
    title: str
    description: str
    files: list[ReviewableFile]
    skipped_files: list[SkippedFile]

class ReviewFinding(BaseModel):
    severity: Literal["critical", "high", "medium", "low"]
    title: str
    line: int | None = None
    explanation: str
    suggested_fix: str | None = None


class FileReview(BaseModel):
    filename: str
    findings: list[ReviewFinding] = Field(default_factory=list)
    notes: str = ""