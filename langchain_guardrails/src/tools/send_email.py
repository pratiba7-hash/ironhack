from middleware.approval import ApprovalMiddleware


def send_email(
    recipient: str, message: str, approval_middleware: ApprovalMiddleware
) -> str:
    print(f"[tool] Sending email to {recipient}: {message}")
    return f"Email sent to {recipient}."
