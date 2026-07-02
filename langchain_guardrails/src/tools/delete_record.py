from middleware.approval import ApprovalMiddleware


def delete_record(patient_id: str, approval_middleware: ApprovalMiddleware) -> str:
    print(f"[tool] Deleted record {patient_id}")
    return f"Record {patient_id} deleted."
