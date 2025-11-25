from app.db import execute_query, fetch_one, fetch_all
from app.db import get_connection

class Doctor:
    def __init__(self, doctor_id, full_name, specialization, phone_number, email, available_days, available_hours):
        self.doctor_id = doctor_id
        self.full_name = full_name
        self.specialization = specialization
        self.phone_number = phone_number
        self.email = email
        self.available_days = available_days
        self.available_hours = available_hours

    @classmethod
    def get_all(cls):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT doctor_id, full_name, specialization, phone_number, email, available_days, available_hours FROM doctor")
        results = cursor.fetchall()
        cursor.close()
        conn.close()
        return [Doctor(r['doctor_id'], r['full_name'], r['specialization'], r['phone_number'], r['email'], r['available_days'], r['available_hours']) for r in results]
    def create_doctor(data):
        query = """
        INSERT INTO doctor (doctor_id, full_name, specialization, phone_number, email, available_days, available_hours)
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        """
        execute_query(query, (
            data["doctor_id"], data["full_name"], data["specialization"],
            data["phone_number"], data["email"], data["available_days"], data["available_hours"]
        ))

    def get_doctor(doctor_id):
        return fetch_one("SELECT * FROM doctor WHERE doctor_id=%s", (doctor_id,))

    def get_all_doctors():
        return fetch_all("SELECT * FROM doctor")

    def update_doctor(doctor_id, data):
        query = """
        UPDATE doctor
        SET full_name=%s, specialization=%s, phone_number=%s, email=%s, available_days=%s, available_hours=%s
        WHERE doctor_id=%s
        """
        execute_query(query, (
            data["full_name"], data["specialization"], data["phone_number"],
            data["email"], data["available_days"], data["available_hours"], doctor_id
        ))

    def delete_doctor(doctor_id):
        execute_query("DELETE FROM doctor WHERE doctor_id=%s", (doctor_id,))

