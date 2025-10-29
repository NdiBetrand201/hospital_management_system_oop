from datetime import datetime
from typing import List, Optional
from patient import Patient
from doctor import Doctor
from appointment import Appointment
from medical_record import MedicalRecord

class HospitalManagementSystem:
    """Main hospital management system"""
    def __init__(self, hospital_name: str):
        self.hospital_name = hospital_name
        self.patients: dict[str, Patient] = {}
        self.doctors: dict[str, Doctor] = {}
        self.appointments: dict[str, Appointment] = {}
        self.medical_records: dict[str, MedicalRecord] = {}
    
    def register_patient(self, name: str, age: int, gender: str, contact: str,
                        blood_group: str, address: str) -> Patient:
        patient_id = f"P{len(self.patients) + 1001}"
        patient = Patient(patient_id, name, age, gender, contact, blood_group, address)
        self.patients[patient_id] = patient
        print(f"\n✓ Patient registered successfully! ID: {patient_id}")
        return patient
    
    def get_patient(self, patient_id: str) -> Optional[Patient]:
        return self.patients.get(patient_id)
    
    def search_patient(self, name: str) -> List[Patient]:
        return [p for p in self.patients.values() if name.lower() in p.name.lower()]
    
    def add_doctor(self, name: str, age: int, gender: str, contact: str,
                   specialization: str, qualification: str, experience_years: int) -> Doctor:
        doctor_id = f"D{len(self.doctors) + 1001}"
        doctor = Doctor(doctor_id, name, age, gender, contact, 
                       specialization, qualification, experience_years)
        self.doctors[doctor_id] = doctor
        print(f"\n✓ Doctor added successfully! ID: {doctor_id}")
        return doctor
    
    def get_doctor(self, doctor_id: str) -> Optional[Doctor]:
        return self.doctors.get(doctor_id)
    
    def get_doctors_by_specialization(self, specialization: str) -> List[Doctor]:
        return [d for d in self.doctors.values() 
                if specialization.lower() in d.specialization.lower()]
    
    def schedule_appointment(self, patient_id: str, doctor_id: str, 
                           date_time: datetime, reason: str) -> Optional[Appointment]:
        patient = self.get_patient(patient_id)
        doctor = self.get_doctor(doctor_id)
        
        if not patient:
            print(f"\n✗ Patient {patient_id} not found!")
            return None
        
        if not doctor:
            print(f"\n✗ Doctor {doctor_id} not found!")
            return None
        
        if not doctor.is_available(date_time):
            print(f"\n✗ Doctor is not available at {date_time.strftime('%Y-%m-%d %H:%M')}")
            return None
        
        appointment = Appointment(patient, doctor, date_time, reason)
        patient.add_appointment(appointment)
        doctor.add_appointment(appointment)
        self.appointments[appointment.appointment_id] = appointment
        
        print(f"\n✓ Appointment scheduled! ID: {appointment.appointment_id}")
        return appointment
    
    def cancel_appointment(self, appointment_id: str) -> bool:
        appointment = self.appointments.get(appointment_id)
        if appointment:
            appointment.cancel()
            print(f"\n✓ Appointment {appointment_id} cancelled successfully!")
            return True
        print(f"\n✗ Appointment {appointment_id} not found!")
        return False
    
    def create_medical_record(self, patient_id: str, doctor_id: str, diagnosis: str,
                             symptoms: List[str], prescription: List[str], 
                             tests: List[str] = None) -> Optional[MedicalRecord]:
        patient = self.get_patient(patient_id)
        doctor = self.get_doctor(doctor_id)
        
        if not patient or not doctor:
            print("\n✗ Patient or Doctor not found!")
            return None
        
        record = MedicalRecord(patient, doctor, diagnosis, symptoms, prescription, tests)
        patient.add_medical_record(record)
        self.medical_records[record.record_id] = record
        
        print(f"\n✓ Medical record created! ID: {record.record_id}")
        return record
    
    def get_patient_records(self, patient_id: str) -> List[MedicalRecord]:
        patient = self.get_patient(patient_id)
        return patient.medical_records if patient else []
    
    def display_patient_info(self, patient_id: str):
        patient = self.get_patient(patient_id)
        if patient:
            info = patient.get_info()
            print(f"\n{'='*60}")
            print(f"  PATIENT INFORMATION")
            print(f"{'='*60}")
            for key, value in info.items():
                print(f"  {key.replace('_', ' ').title():.<25} {value}")
            print(f"{'='*60}")
        else:
            print(f"\n✗ Patient {patient_id} not found!")
    
    def display_doctor_info(self, doctor_id: str):
        doctor = self.get_doctor(doctor_id)
        if doctor:
            info = doctor.get_info()
            print(f"\n{'='*60}")
            print(f"  DOCTOR INFORMATION")
            print(f"{'='*60}")
            for key, value in info.items():
                print(f"  {key.replace('_', ' ').title():.<25} {value}")
            print(f"{'='*60}")
        else:
            print(f"\n✗ Doctor {doctor_id} not found!")
    
    def display_appointment(self, appointment_id: str):
        appointment = self.appointments.get(appointment_id)
        if appointment:
            details = appointment.get_details()
            print(f"\n{'='*60}")
            print(f"  APPOINTMENT DETAILS")
            print(f"{'='*60}")
            for key, value in details.items():
                print(f"  {key.replace('_', ' ').title():.<25} {value}")
            print(f"{'='*60}")
        else:
            print(f"\n✗ Appointment {appointment_id} not found!")
    
    def list_all_patients(self):
        if not self.patients:
            print("\n✗ No patients registered yet!")
            return
        
        print(f"\n{'='*80}")
        print(f"  ALL PATIENTS ({len(self.patients)} total)")
        print(f"{'='*80}")
        print(f"  {'ID':<10} {'Name':<25} {'Age':<5} {'Contact':<15}")
        print(f"  {'-'*76}")
        for patient in self.patients.values():
            print(f"  {patient.person_id:<10} {patient.name:<25} {patient.age:<5} {patient.contact:<15}")
        print(f"{'='*80}")
    
    def list_all_doctors(self):
        if not self.doctors:
            print("\n✗ No doctors registered yet!")
            return
        
        print(f"\n{'='*80}")
        print(f"  ALL DOCTORS ({len(self.doctors)} total)")
        print(f"{'='*80}")
        print(f"  {'ID':<10} {'Name':<25} {'Specialization':<20}")
        print(f"  {'-'*76}")
        for doctor in self.doctors.values():
            print(f"  {doctor.person_id:<10} {doctor.name:<25} {doctor.specialization:<20}")
        print(f"{'='*80}")
    
    def list_all_appointments(self):
        if not self.appointments:
            print("\n✗ No appointments scheduled yet!")
            return
        
        print(f"\n{'='*100}")
        print(f"  ALL APPOINTMENTS ({len(self.appointments)} total)")
        print(f"{'='*100}")
        print(f"  {'ID':<12} {'Patient':<20} {'Doctor':<20} {'Date & Time':<17} {'Status':<12}")
        print(f"  {'-'*96}")
        for apt in self.appointments.values():
            print(f"  {apt.appointment_id:<12} {apt.patient.name:<20} {apt.doctor.name:<20} "
                  f"{apt.date_time.strftime('%Y-%m-%d %H:%M'):<17} {apt.status:<12}")
        print(f"{'='*100}")
    
    def display_medical_record(self, record_id: str):
        record = self.medical_records.get(record_id)
        if record:
            details = record.get_details()
            print(f"\n{'='*60}")
            print(f"  MEDICAL RECORD")
            print(f"{'='*60}")
            print(f"  Record ID: {details['record_id']}")
            print(f"  Patient: {details['patient_name']}")
            print(f"  Doctor: {details['doctor_name']}")
            print(f"  Date: {details['date']}")
            print(f"  Diagnosis: {details['diagnosis']}")
            print(f"  Symptoms: {', '.join(details['symptoms'])}")
            print(f"  Prescription:")
            for rx in details['prescription']:
                print(f"    - {rx}")
            if details['tests']:
                print(f"  Tests: {', '.join(details['tests'])}")
            if details['follow_up_date']:
                print(f"  Follow-up Date: {details['follow_up_date']}")
            if details['notes']:
                print(f"  Notes: {details['notes']}")
            print(f"{'='*60}")
        else:
            print(f"\n✗ Medical record {record_id} not found!")
