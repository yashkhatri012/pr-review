from app.llm.llm import get_llm
from app.prompts import SYSTEM_PROMPT
from app.models.github import (
    PreparedPullRequest,
    ReviewableFile,
    FileReview
)


def review_file(
    pr: PreparedPullRequest,
    file: ReviewableFile
) -> FileReview:

    llm = get_llm()
    structured_llm = llm.with_structured_output(FileReview)

    user_prompt = f"""
    PR Title: {pr.title}
    PR Description: {pr.description}

    Filename: {file.filename}
    Status: {file.status}
    Additions: {file.additions}
    Deletions: {file.deletions}

    Code Diff:
    {file.patch}

    Full Source Code:
    {file.content if file.content is not None else "Unavailable"}
    """

    result = structured_llm.invoke([
        ("system", SYSTEM_PROMPT),
        ("human", user_prompt)
    ])

    return result