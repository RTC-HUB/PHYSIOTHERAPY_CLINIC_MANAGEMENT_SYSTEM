from app.db import execute_query, fetch_one, fetch_all, get_connection

class Bill:
    def __init__(self, bill_id, patient_id, total_amount, date, payment_status, payment_mode, discount):
        self.bill_id = bill_id
        self.patient_id = patient_id
        self.total_amount = total_amount
        self.date = date
        self.payment_status = payment_status
        self.payment_mode = payment_mode
        self.discount = discount
        

    @staticmethod
    def get_all():
        results = fetch_all("SELECT * FROM bill")
        return [Bill(r['bill_id'], r['patient_id'], r['total_amount'], r['date'], r['payment_status'], r['payment_mode'], r['discount']) for r in results]

    def create_bill(data):
        query = """
        INSERT INTO bill (bill_id, patient_id, total_amount, date, payment_status, payment_mode, discount)
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        """
        execute_query(query, (
            data["bill_id"], data["patient_id"], data["total_amount"], data["date"],
            data["payment_status"], data["payment_mode"], data["discount"]
        ))

    def get_bill(bill_id):
        return fetch_one("SELECT * FROM bill WHERE bill_id=%s", (bill_id,))

    def get_all_bills():
        return fetch_all("SELECT * FROM bill")

    def update_bill(bill_id, data):
        query = """
        UPDATE bill
        SET patient_id=%s, total_amount=%s, date=%s, payment_status=%s, payment_mode=%s, discount=%s
        WHERE bill_id=%s
        """
        execute_query(query, (
            data["patient_id"], data["total_amount"], data["date"], data["payment_status"],
            data["payment_mode"], data["discount"], bill_id
        ))

    def delete_bill(bill_id):
        execute_query("DELETE FROM bill WHERE bill_id=%s", (bill_id,))
