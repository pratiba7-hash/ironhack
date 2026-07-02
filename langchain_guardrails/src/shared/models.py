from dataclasses import dataclass


@dataclass
class PatientRecord:
    patient_id: str
    name: str
    email: str
    age: int
    condition: str
    notes: str
