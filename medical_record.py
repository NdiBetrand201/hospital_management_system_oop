from datetime import datetime, timedelta
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from patient import Patient
    from doctor import Doctor

class MedicalRecord:
    """Medical record class for storing patient diagnoses and treatments"""
    record_counter = 5000
    
    def __init__(self, patient: 'Patient', doctor: 'Doctor', diagnosis: str, 
                 symptoms: List[str], prescription: List[str], tests: List[str] = None):
        MedicalRecord.record_counter += 1
        self.record_id = f"MR{MedicalRecord.record_counter}"
        self.patient = patient
        self.doctor = doctor
        self.date = datetime.now()
        self.diagnosis = diagnosis
        self.symptoms = symptoms
        self.prescription = prescription
        self.tests = tests or []
        self.follow_up_date = None
        self.notes = ""
    
    def add_follow_up(self, days: int):
        self.follow_up_date = datetime.now() + timedelta(days=days)
    
    def add_notes(self, notes: str):
        self.notes = notes
    
    def get_details(self) -> dict:
        return {
            'record_id': self.record_id,
            'patient_name': self.patient.name,
            'doctor_name': self.doctor.name,
            'date': self.date.strftime('%Y-%m-%d'),
            'diagnosis': self.diagnosis,
            'symptoms': self.symptoms,
            'prescription': self.prescription,
            'tests': self.tests,
            'follow_up_date': self.follow_up_date.strftime('%Y-%m-%d') if self.follow_up_date else None,
            'notes': self.notes
        }