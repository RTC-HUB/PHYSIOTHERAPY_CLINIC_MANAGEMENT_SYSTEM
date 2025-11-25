from app.db import execute_query, fetch_one, fetch_all, get_connection

class Consultation:
    def __init__(self, form_id, appointment_id, symptoms, diagnosis, treatment_plan, follow_up_required, therapist_comments):
        self.form_id = form_id
        self.appointment_id = appointment_id
        self.symptoms = symptoms
        self.diagnosis = diagnosis
        self.treatment_plan = treatment_plan
        self.follow_up_required = follow_up_required
        self.therapist_comments = therapist_comments
        
    @classmethod
    def get_all(cls):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT form_id, appointment_id, symptoms, diagnosis, treatment_plan, follow_up_required, therapist_comments FROM consultation_details")
        results = cursor.fetchall()
        cursor.close()
        conn.close()
        return [Consultation(r['form_id'], r['appointment_id'], r['symptoms'], r['diagnosis'], r['treatment_plan'], r['follow_up_required'], r['therapist_comments']) for r in results]

    def create_consultation(data):
        query = """
        INSERT INTO consultation_details (form_id, appointment_id, symptoms, diagnosis, treatment_plan, follow_up_required, therapist_comments)
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        """
        execute_query(query, (
            data["form_id"], data["appointment_id"], data["symptoms"], data["diagnosis"],
            data["treatment_plan"], data["follow_up_required"], data["therapist_comments"]
        ))

    def get_consultation(form_id):
        return fetch_one("SELECT * FROM consultation_details WHERE form_id=%s", (form_id,))

    def get_all_consultations():
        return fetch_all("SELECT * FROM consultation_details")

    def update_consultation(form_id, data):
        query = """
        UPDATE consultation_details
        SET appointment_id=%s, symptoms=%s, diagnosis=%s, treatment_plan=%s, follow_up_required=%s, therapist_comments=%s
        WHERE form_id=%s
        """
        execute_query(query, (
            data["appointment_id"], data["symptoms"], data["diagnosis"], data["treatment_plan"],
            data["follow_up_required"], data["therapist_comments"], form_id
        ))

    def delete_consultation(form_id):
        execute_query("DELETE FROM consultation_details WHERE form_id=%s", (form_id,))
