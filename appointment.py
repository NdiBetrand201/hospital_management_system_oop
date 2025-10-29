from datetime import datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from patient import Patient
    from doctor import Doctor

class Appointment:
    """Appointment class for scheduling patient-doctor meetings"""
    appointment_counter = 1000
    
    def __init__(self, patient: 'Patient', doctor: 'Doctor', date_time: datetime, reason: str):
        Appointment.appointment_counter += 1
        self.appointment_id = f"APT{Appointment.appointment_counter}"
        self.patient = patient
        self.doctor = doctor
        self.date_time = date_time
        self.reason = reason
        self.status = "Scheduled"
        self.created_at = datetime.now()
        self.notes = ""
    
    def cancel(self):
        self.status = "Cancelled"
    
    def complete(self, notes: str = ""):
        self.status = "Completed"
        self.notes = notes
    
    def reschedule(self, new_date_time: datetime) -> bool:
        if self.doctor.is_available(new_date_time):
            self.date_time = new_date_time
            return True
        return False
    
    def get_details(self) -> dict:
        return {
            'appointment_id': self.appointment_id,
            'patient_name': self.patient.name,
            'patient_id': self.patient.person_id,
            'doctor_name': self.doctor.name,
            'doctor_id': self.doctor.person_id,
            'specialization': self.doctor.specialization,
            'date_time': self.date_time.strftime('%Y-%m-%d %H:%M'),
            'reason': self.reason,
            'status': self.status,
            'notes': self.notes
        }
