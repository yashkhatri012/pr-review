from pydantic import BaseModel, Field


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