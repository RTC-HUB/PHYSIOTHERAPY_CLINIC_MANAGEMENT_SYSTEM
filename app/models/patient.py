from app.db import execute_query, fetch_one, fetch_all
from app.db import get_connection
class Patient:
    def __init__(self, patient_id, full_name, age, gender, phone_number, email, address, medical_history, emergency_contact):
        self.patient_id = patient_id
        self.full_name = full_name
        self.age = age
        self.gender = gender
        self.phone_number = phone_number
        self.email = email
        self.address = address
        self.medical_history = medical_history
        self.emergency_contact = emergency_contact

    @staticmethod
    def get_all():
        results = fetch_all("SELECT * FROM patient")
        return [
            Patient(
                r["patient_id"],
                r["full_name"],
                r["age"],
                r["gender"],
                r["phone_number"],
                r["email"],
                r["address"],
                r["medical_history"],
                r["emergency_contact"],
            )
            for r in results
        ]
    def create_patient(data):
        query = """
        INSERT INTO patient (patient_id, full_name, age, gender, phone_number, email, address, medical_history, emergency_contact)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """
        execute_query(query, (
            data["patient_id"], data["full_name"], data["age"], data["gender"],
            data["phone_number"], data["email"], data["address"],
            data["medical_history"], data["emergency_contact"]
        ))

    def get_patient(patient_id):
        return fetch_one("SELECT * FROM patient WHERE patient_id=%s", (patient_id,))

    def get_all_patients():
        return fetch_all("SELECT * FROM patient")

    def update_patient(patient_id, data):
        query = """
        UPDATE patient
        SET full_name=%s, age=%s, gender=%s, phone_number=%s, email=%s,
            address=%s, medical_history=%s, emergency_contact=%s
        WHERE patient_id=%s
        """
        execute_query(query, (
            data["full_name"], data["age"], data["gender"], data["phone_number"], data["email"],
            data["address"], data["medical_history"], data["emergency_contact"], patient_id
        ))

    def delete_patient(patient_id):
        execute_query("DELETE FROM patient WHERE patient_id=%s", (patient_id,))

