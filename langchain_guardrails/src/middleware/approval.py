class ApprovalMiddleware:
    def __init__(self, require_approval: bool = True) -> None:
        self.require_approval = require_approval

    def request_approval(self, action: str, prompt: str):
        if not self.require_approval or action not in {"send_email", "delete_record"}:
            return True, "No approval required"
        if "approve" in prompt.lower() or "yes" in prompt.lower():
            return True, f"{action} approved"
        return False, f"{action} requires human approval"
