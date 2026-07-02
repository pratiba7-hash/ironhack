from typing import List

from agent.fake_db import search_patients
from shared.models import PatientRecord


def search_patient_records(query: str, patient_db: List[PatientRecord]) -> str:
    matches = search_patients(patient_db, query)
    if not matches:
        return "No matching patient records found."

    lines = [
        f"{patient.patient_id}: {patient.name} ({patient.condition})"
        for patient in matches
    ]
    return "\n".join(lines)
