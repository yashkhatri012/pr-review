from app.agents.base import BaseReviewAgent


class SecurityAgent(BaseReviewAgent):

    agent_name = "security"

    @property
    def focus_description(self) -> str:
        return """
        Focus exclusively on security issues:

        - Authentication and authorization
        - Injection vulnerabilities
        - Unsafe input handling
        - Hardcoded secrets
        - Sensitive data exposure
        - Unsafe API usage
        - Missing security validations
        """