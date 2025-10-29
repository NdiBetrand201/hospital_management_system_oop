import os
from datetime import datetime
from hospital_management_system import HospitalManagementSystem


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header(title):
    print(f"\n{'*'*70}")
    print(f"  {title.center(66)}")
    print(f"{'*'*70}\n")


def print_menu():
    print("\n" + "="*70)
    print("  MAIN MENU".center(70))
    print("="*70)
    print("  1.  Register New Patient")
    print("  2.  Add New Doctor")
    print("  3.  Schedule Appointment")
    print("  4.  Create Medical Record")
    print("  5.  View Patient Information")
    print("  6.  View Doctor Information")
    print("  7.  View Appointment Details")
    print("  8.  View Medical Record")
    print("  9.  List All Patients")
    print("  10. List All Doctors")
    print("  11. List All Appointments")
    print("  12. Search Patient by Name")
    print("  13. Search Doctors by Specialization")
    print("  14. Cancel Appointment")
    print("  15. View Patient Medical History")
    print("  0.  Exit")
    print("="*70)


def get_input(prompt, input_type=str, allow_empty=False):
    while True:
        try:
            value = input(prompt).strip()
            if not value and not allow_empty:
                print("  ✗ This field cannot be empty!")
                continue
            if value == "" and allow_empty:
                return None
            return input_type(value)
        except ValueError:
            print(f"  ✗ Invalid input! Please enter a valid {input_type.__name__}.")


def get_date_time_input():
    while True:
        try:
            date_str = input("  Enter date (YYYY-MM-DD): ").strip()
            time_str = input("  Enter time (HH:MM): ").strip()
            date_time = datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M")
            if date_time < datetime.now():
                print("  ✗ Cannot schedule appointments in the past!")
                continue
            return date_time
        except ValueError:
            print("  ✗ Invalid date/time format! Please try again.")


def main():
    hms = HospitalManagementSystem("City General Hospital")
    
    # Add some sample data
    hms.add_doctor("Dr. Sarah Johnson", 45, "Female", "555-0201", 
                   "Cardiology", "MD, FACC", 15)
    hms.add_doctor("Dr. Michael Chen", 38, "Male", "555-0202",
                   "General Medicine", "MBBS, MD", 10)
    hms.add_doctor("Dr. Emily White", 42, "Female", "555-0203",
                   "Pediatrics", "MD, FAAP", 12)
    
    clear_screen()
    print_header(f"Welcome to {hms.hospital_name} Management System")
    
    while True:
        print_menu()
        choice = get_input("\n  Enter your choice: ", str)
        
        if choice == '1':
            print("\n" + "-"*70)
            print("  PATIENT REGISTRATION")
            print("-"*70)
            name = get_input("  Enter patient name: ")
            age = get_input("  Enter age: ", int)
            gender = get_input("  Enter gender (Male/Female/Other): ")
            contact = get_input("  Enter contact number: ")
            blood_group = get_input("  Enter blood group: ")
            address = get_input("  Enter address: ")
            hms.register_patient(name, age, gender, contact, blood_group, address)
        
        elif choice == '2':
            print("\n" + "-"*70)
            print("  DOCTOR REGISTRATION")
            print("-"*70)
            name = get_input("  Enter doctor name: ")
            age = get_input("  Enter age: ", int)
            gender = get_input("  Enter gender (Male/Female/Other): ")
            contact = get_input("  Enter contact number: ")
            specialization = get_input("  Enter specialization: ")
            qualification = get_input("  Enter qualification: ")
            experience = get_input("  Enter years of experience: ", int)
            hms.add_doctor(name, age, gender, contact, specialization, qualification, experience)
        
        elif choice == '3':
            print("\n" + "-"*70)
            print("  SCHEDULE APPOINTMENT")
            print("-"*70)
            hms.list_all_patients()
            patient_id = get_input("  Enter patient ID: ")
            hms.list_all_doctors()
            doctor_id = get_input("  Enter doctor ID: ")
            print()
            date_time = get_date_time_input()
            reason = get_input("  Enter reason for appointment: ")
            hms.schedule_appointment(patient_id, doctor_id, date_time, reason)
        
        elif choice == '4':
            print("\n" + "-"*70)
            print("  CREATE MEDICAL RECORD")
            print("-"*70)
            patient_id = get_input("  Enter patient ID: ")
            doctor_id = get_input("  Enter doctor ID: ")
            diagnosis = get_input("  Enter diagnosis: ")
            
            symptoms = []
            print("  Enter symptoms (press Enter on empty line to finish):")
            while True:
                symptom = input("    - ").strip()
                if not symptom:
                    break
                symptoms.append(symptom)
            
            prescription = []
            print("  Enter prescription (press Enter on empty line to finish):")
            while True:
                rx = input("    - ").strip()
                if not rx:
                    break
                prescription.append(rx)
            
            tests = []
            print("  Enter tests (press Enter on empty line to finish):")
            while True:
                test = input("    - ").strip()
                if not test:
                    break
                tests.append(test)
            
            record = hms.create_medical_record(patient_id, doctor_id, diagnosis, 
                                               symptoms, prescription, tests if tests else None)
            
            if record:
                follow_up = input("  Add follow-up appointment? (y/n): ").strip().lower()
                if follow_up == 'y':
                    days = get_input("  Follow-up after how many days? ", int)
                    record.add_follow_up(days)
                    print(f"  ✓ Follow-up scheduled for {record.follow_up_date.strftime('%Y-%m-%d')}")
        
        elif choice == '5':
            patient_id = get_input("\n  Enter patient ID: ")
            hms.display_patient_info(patient_id)
        
        elif choice == '6':
            doctor_id = get_input("\n  Enter doctor ID: ")
            hms.display_doctor_info(doctor_id)
        
        elif choice == '7':
            appointment_id = get_input("\n  Enter appointment ID: ")
            hms.display_appointment(appointment_id)
        
        elif choice == '8':
            record_id = get_input("\n  Enter medical record ID: ")
            hms.display_medical_record(record_id)
        
        elif choice == '9':
            hms.list_all_patients()
        
        elif choice == '10':
            hms.list_all_doctors()
        
        elif choice == '11':
            hms.list_all_appointments()
        
        elif choice == '12':
            name = get_input("\n  Enter patient name to search: ")
            patients = hms.search_patient(name)
            if patients:
                print(f"\n  Found {len(patients)} patient(s):")
                for p in patients:
                    print(f"    ID: {p.person_id} | Name: {p.name} | Contact: {p.contact}")
            else:
                print("\n  ✗ No patients found!")
        
        elif choice == '13':
            spec = get_input("\n  Enter specialization to search: ")
            doctors = hms.get_doctors_by_specialization(spec)
            if doctors:
                print(f"\n  Found {len(doctors)} doctor(s):")
                for d in doctors:
                    print(f"    ID: {d.person_id} | Name: {d.name} | Specialization: {d.specialization}")
            else:
                print("\n  ✗ No doctors found!")
        
        elif choice == '14':
            appointment_id = get_input("\n  Enter appointment ID to cancel: ")
            hms.cancel_appointment(appointment_id)
        
        elif choice == '15':
            patient_id = get_input("\n  Enter patient ID: ")
            records = hms.get_patient_records(patient_id)
            if records:
                print(f"\n  Found {len(records)} medical record(s):")
                for record in records:
                    print(f"\n  Record ID: {record.record_id}")
                    print(f"  Date: {record.date.strftime('%Y-%m-%d')}")
                    print(f"  Doctor: {record.doctor.name}")
                    print(f"  Diagnosis: {record.diagnosis}")
                    print(f"  {'-'*60}")
            else:
                print("\n  ✗ No medical records found!")
        
        elif choice == '0':
            print("\n" + "="*70)
            print("  Thank you for using Hospital Management System!".center(70))
            print("="*70 + "\n")
            break
        
        else:
            print("\n  ✗ Invalid choice! Please try again.")
        
        input("\n  Press Enter to continue...")


if __name__ == "__main__":
    main()
