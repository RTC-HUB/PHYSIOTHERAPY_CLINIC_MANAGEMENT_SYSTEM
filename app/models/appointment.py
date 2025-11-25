from app.db import execute_query, fetch_one, fetch_all, get_connection

class Appointment:
    def __init__(self, appointment_id, patient_id, doctor_id, date_time, status, notes, created_by):
        self.appointment_id = appointment_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.date_time = date_time
        self.status = status
        self.notes = notes
        self.created_by = created_by

    @classmethod
    def get_all(cls):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT appointment_id, patient_id, doctor_id, date_time, status, notes, created_by FROM appointment")
        results = cursor.fetchall()
        cursor.close()
        conn.close()
        return [Appointment(r['appointment_id'], r['patient_id'], r['doctor_id'], r['date_time'], r['status'], r['notes'], r['created_by']) for r in results] 

    def create_appointment(data):
        query = """
        INSERT INTO appointment (appointment_id, patient_id, doctor_id, date_time, status, notes, created_by)
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        """
        execute_query(query, (
            data["appointment_id"], data["patient_id"], data["doctor_id"], data["date_time"],
            data["status"], data["notes"], data["created_by"]
        ))

    def get_appointment(appointment_id):
        return fetch_one("SELECT * FROM appointment WHERE appointment_id=%s", (appointment_id,))

    def get_all_appointments():
        return fetch_all("SELECT * FROM appointment")

    def update_appointment(appointment_id, data):
        query = """
        UPDATE appointment
        SET patient_id=%s, doctor_id=%s, date_time=%s, status=%s, notes=%s, created_by=%s
        WHERE appointment_id=%s
        """
        execute_query(query, (
            data["patient_id"], data["doctor_id"], data["date_time"], data["status"],
            data["notes"], data["created_by"], appointment_id
        ))

    def delete_appointment(appointment_id):
        execute_query("DELETE FROM appointment WHERE appointment_id=%s", (appointment_id,))

