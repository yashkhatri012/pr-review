from app.agents.base import BaseReviewAgent


class LogicAgent(BaseReviewAgent):

    agent_name = "logic"

    @property
    def focus_description(self) -> str:
        return """
        Focus exclusively on:
        - Logical errors
        - Incorrect control flow
        - Unhandled edge cases
        - Incorrect assumptions
        - State management issues
        - Incorrect return values
        - Exception handling issues
        """