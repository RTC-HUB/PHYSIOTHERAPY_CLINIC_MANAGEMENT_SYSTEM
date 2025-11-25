from app.db import execute_query, fetch_one, fetch_all, get_connection

class Maintenance:
    def __init__(self, maintenance_id, equipment_id, date, performed_by, details, cost, next_due_date):
        self.maintenance_id = maintenance_id
        self.equipment_id = equipment_id
        self.date = date
        self.performed_by = performed_by
        self.details = details
        self.cost = cost
        self.next_due_date = next_due_date
        

    @staticmethod
    def get_all():
        results = fetch_all("SELECT * FROM maintenance")
        return [Maintenance(r['maintenance_id'], r['equipment_id'], r['date'], r['performed_by'], r['details'], r['cost'], r['next_due_date']) for r in results]

    def create_maintenance(data):
        query = """
        INSERT INTO maintenance (maintenance_id, equipment_id, date, performed_by, details, cost, next_due_date)
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        """
        execute_query(query, (
            data["maintenance_id"], data["equipment_id"], data["date"], data["performed_by"],
            data["details"], data["cost"], data["next_due_date"]
        ))

    def get_maintenance(maintenance_id):
        return fetch_one("SELECT * FROM maintenance WHERE maintenance_id=%s", (maintenance_id,))

    def get_all_maintenance():
        return fetch_all("SELECT * FROM maintenance")

    def update_maintenance(maintenance_id, data):
        query = """
        UPDATE maintenance
        SET equipment_id=%s, date=%s, performed_by=%s, details=%s, cost=%s, next_due_date=%s
        WHERE maintenance_id=%s
        """
        execute_query(query, (
            data["equipment_id"], data["date"], data["performed_by"], data["details"],
            data["cost"], data["next_due_date"], maintenance_id
        ))

    def delete_maintenance(maintenance_id):
        execute_query("DELETE FROM maintenance WHERE maintenance_id=%s", (maintenance_id,))

