import json
from typing import List

from shared.config import DATA_PATH
from shared.models import PatientRecord


def load_patients() -> List[PatientRecord]:
    with DATA_PATH.open("r", encoding="utf-8") as handle:
        raw_patients = json.load(handle)
    return [PatientRecord(**patient) for patient in raw_patients]


def search_patients(patients: List[PatientRecord], query: str) -> List[PatientRecord]:
    lowered = query.lower()
    matches: List[PatientRecord] = []
    for patient in patients:
        if (
            lowered in patient.name.lower()
            or lowered in patient.condition.lower()
            or lowered in patient.notes.lower()
        ):
            matches.append(patient)
    return matches
