from typing import Callable, Dict

from tools.delete_record import delete_record
from tools.search_medical_literature import search_medical_literature
from tools.search_patient_records import search_patient_records
from tools.send_email import send_email


def get_tool_registry(patient_db, approval_middleware) -> Dict[str, Callable[..., str]]:
    return {
        "search_patient_records": lambda query: search_patient_records(
            query, patient_db
        ),
        "search_medical_literature": lambda query: search_medical_literature(query),
        "send_email": lambda recipient, message: send_email(
            recipient, message, approval_middleware
        ),
        "delete_record": lambda patient_id: delete_record(
            patient_id, approval_middleware
        ),
    }
