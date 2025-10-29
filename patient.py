from datetime import datetime
from typing import List, TYPE_CHECKING
from person import Person

if TYPE_CHECKING:
    from medical_record import MedicalRecord
    from appointment import Appointment

class Patient(Person):
    """Patient class with medical history and appointments"""
    def __init__(self, patient_id: str, name: str, age: int, gender: str, contact: str, 
                 blood_group: str, address: str):
        super().__init__(patient_id, name, age, gender, contact)
        self.blood_group = blood_group
        self.address = address
        self.medical_records: List['MedicalRecord'] = []
        self.appointments: List['Appointment'] = []
        self.registration_date = datetime.now()
    
    def add_medical_record(self, record: 'MedicalRecord'):
        self.medical_records.append(record)
    
    def add_appointment(self, appointment: 'Appointment'):
        self.appointments.append(appointment)
    
    def get_medical_history(self) -> List[dict]:
        return [record.get_details() for record in self.medical_records]
    
    def get_upcoming_appointments(self) -> List['Appointment']:
        now = datetime.now()
        return [apt for apt in self.appointments 
                if apt.date_time > now and apt.status == "Scheduled"]
    
    def get_info(self) -> dict:
        info = super().get_info()
        info.update({
            'blood_group': self.blood_group,
            'address': self.address,
            'registration_date': self.registration_date.strftime('%Y-%m-%d'),
            'total_appointments': len(self.appointments),
            'total_records': len(self.medical_records)
        })
        return info


# ============================================
# doctor.py
# ============================================
from datetime import datetime
from typing import List, TYPE_CHECKING
from person import Person

if TYPE_CHECKING:
    from appointment import Appointment

class Doctor(Person):
    """Doctor class with specialization and availability"""
    def __init__(self, doctor_id: str, name: str, age: int, gender: str, contact: str,
                 specialization: str, qualification: str, experience_years: int):
        super().__init__(doctor_id, name, age, gender, contact)
        self.specialization = specialization
        self.qualification = qualification
        self.experience_years = experience_years
        self.appointments: List['Appointment'] = []
        self.available_days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
        self.consultation_hours = {'start': '09:00', 'end': '17:00'}
    
    def add_appointment(self, appointment: 'Appointment'):
        self.appointments.append(appointment)
    
    def get_schedule(self, date: datetime) -> List['Appointment']:
        return [apt for apt in self.appointments 
                if apt.date_time.date() == date.date()]
    
    def is_available(self, date_time: datetime) -> bool:
        day_name = date_time.strftime('%A')
        if day_name not in self.available_days:
            return False
        
        for apt in self.appointments:
            if apt.date_time == date_time and apt.status == "Scheduled":
                return False
        return True
    
    def get_info(self) -> dict:
        info = super().get_info()
        info.update({
            'specialization': self.specialization,
            'qualification': self.qualification,
            'experience_years': self.experience_years,
            'total_appointments': len(self.appointments)
        })
        return info

