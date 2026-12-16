from pydantic import BaseModel, Field
from typing import Literal


# =========================
# GitHub Data Models
# =========================

class ChangedFile(BaseModel):
    filename: str
    status: str
    patch: str
    additions: int = Field(ge=0)
    deletions: int = Field(ge=0)


class PullRequest(BaseModel):
    owner: str
    repo: str
    number: int = Field(gt=0)
    title: str
    description: str
    base_branch: str
    head_branch: str
    base_sha: str
    head_sha: str
    files: list[ChangedFile]
    head_repository: str | None = None


# =========================
# PR Processing Models
# =========================

class SkippedFile(BaseModel):
    filename: str

class ReviewableFile(ChangedFile):
    content: str | None = None
    context_note: str = ""
    


class PreparedPullRequest(PullRequest):
    files: list[ReviewableFile]
    skipped_files: list[SkippedFile] = Field(
        default_factory=list
    )




