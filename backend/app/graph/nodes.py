from app.graph.state import ReviewState
from app.models.agents import AgentReview, ReviewReport

from app.github_services.github_client import fetch_pull_request
from app.github_services.pr_processor import prepare_pull_request

from app.agents.base import BaseReviewAgent
from app.agents.security import SecurityAgent
from app.agents.logic import LogicAgent

def fetch_pr_node(state: ReviewState) -> dict:
    return {
        "pr": fetch_pull_request(state.pr_url)
    }


def prepare_pr_node(state: ReviewState) -> dict:
    return {
        "prepared_pr": prepare_pull_request(state.pr)
    }


def run_agent(
    state: ReviewState,
    agent: BaseReviewAgent
) -> dict:

    pr = state.prepared_pr

    reviews = [
        agent.review(pr, file)
        for file in pr.files
    ]

    return {
        "agent_reviews": [
            AgentReview(
                agent_name=agent.agent_name,
                reviews=reviews
            )
        ]
    }


def security_node(state: ReviewState) -> dict:
    return run_agent(state, SecurityAgent())


def logic_node(state: ReviewState) -> dict:
    return run_agent(state, LogicAgent())




def generate_report_node(state: ReviewState) -> dict:

    pr = state.prepared_pr

    total_findings = sum(
        len(review.findings)
        for agent in state.agent_reviews
        for review in agent.reviews
    )

    reviewed_files = {
        review.filename
        for agent in state.agent_reviews
        for review in agent.reviews
    }

    report = ReviewReport(
        repository=f"{pr.owner}/{pr.repo}",
        pr_number=pr.number,
        title=pr.title,
        total_files=len(state.pr.files),
        reviewed_files=len(reviewed_files),
        skipped_files=pr.skipped_files,
        total_findings=total_findings,
        agent_reviews=state.agent_reviews
    )

    return {"report": report}