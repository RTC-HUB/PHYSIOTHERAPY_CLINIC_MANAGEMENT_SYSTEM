from app.db import execute_query, fetch_one, fetch_all
from app.db import get_connection

class Equipment:
    def __init__(self, equipment_id, name, quantity, equipment_condition, purchase_date, last_maintenance, warranty_expiry):
        self.equipment_id = equipment_id
        self.name = name
        self.quantity = quantity
        self.equipment_condition = equipment_condition
        self.purchase_date = purchase_date
        self.last_maintenance = last_maintenance
        self.warranty_expiry = warranty_expiry

    @classmethod
    def get_all(cls):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT equipment_id, name, quantity, equipment_condition, purchase_date, last_maintenance, warranty_expiry 
            FROM equipment
        """)
        results = cursor.fetchall()
        cursor.close()
        conn.close()
        return [cls(
            r['equipment_id'],
            r['name'],
            r['quantity'],
            r['equipment_condition'],
            r['purchase_date'],
            r['last_maintenance'],
            r['warranty_expiry']
        ) for r in results]

    def create_equipment(data):
        query = """
        INSERT INTO equipment (equipment_id, name, quantity, equipment_condition, purchase_date, last_maintenance, warranty_expiry)
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        """
        execute_query(query, (
            data["equipment_id"], data["name"], data["quantity"], data["equipment_condition"],
            data["purchase_date"], data["last_maintenance"], data["warranty_expiry"]
        ))

    def get_equipment(equipment_id):
        return fetch_one("SELECT * FROM equipment WHERE equipment_id=%s", (equipment_id,))

    def get_all_equipment():
        return fetch_all("SELECT * FROM equipment")

    def update_equipment(equipment_id, data):
        query = """
        UPDATE equipment
        SET name=%s, quantity=%s, equipment_condition=%s, purchase_date=%s, last_maintenance=%s, warranty_expiry=%s
        WHERE equipment_id=%s
        """
        execute_query(query, (
            data["name"], data["quantity"], data["equipment_condition"],
            data["purchase_date"], data["last_maintenance"], data["warranty_expiry"], equipment_id
        ))

    def delete_equipment(equipment_id):
        execute_query("DELETE FROM equipment WHERE equipment_id=%s", (equipment_id,))
