from datetime import datetime
from typing import List


from appointment import Appointment
from person import Person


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
