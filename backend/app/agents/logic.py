from app.agents.base import BaseReviewAgent


class LogicAgent(BaseReviewAgent):

    agent_name = "logic"

    @property
    def focus_description(self) -> str:
        return """
    Do not merely verify that the implementation achieves
    the stated purpose of the pull request.

    Investigate whether the changes introduce regressions
    in existing functionality.

    For every meaningful change, consider:

    1. Behaviour before and after the change.
    2. State lifecycle and state invalidation.
    3. Side effects on callers and dependent components.
    4. Assumptions about object lifetime.
    5. Development versus production behaviour.
    6. Unhandled edge cases and failure scenarios.
    7. Existing functionality that may silently break.

    Treat the PR author's description as intended behaviour,
    not as evidence of correctness.

    Only report findings supported by code evidence.
    If additional context is required, identify what is
    missing rather than assuming the change is correct.
    """