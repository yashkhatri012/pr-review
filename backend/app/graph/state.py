import operator
from typing import Annotated
from pydantic import BaseModel, Field

from app.models.agents import (
    
    AgentReview,
    ReviewReport
)
from app.models.github import (
    
    PullRequest,
    PreparedPullRequest,
)




class ReviewState(BaseModel):
    pr_url: str

    pr: PullRequest | None = None
    prepared_pr: PreparedPullRequest | None = None

    agent_reviews: Annotated[
        list[AgentReview], operator.add
    ] = Field(default_factory=list)

    report: ReviewReport | None = None