from app.db import execute_query, fetch_one, fetch_all, get_connection

class Employee:
    def __init__(self, employee_id, full_name, role, phone_number, email, salary, join_date, shift):
        self.employee_id = employee_id
        self.full_name = full_name
        self.role = role
        self.phone_number = phone_number
        self.email = email
        self.salary = salary
        self.join_date = join_date
        self.shift = shift

    @classmethod
    def get_all(cls):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT employee_id, full_name, role, phone_number, email, salary, join_date, shift 
            FROM employee
        """)
        results = cursor.fetchall()
        cursor.close()
        conn.close()
        return [Employee(r['employee_id'], r['full_name'], r['role'], r['phone_number'], r['email'], r['salary'], r['join_date'], r['shift']) for r in results]

    @staticmethod
    def create_employee(data):
        query = """
        INSERT INTO employee (employee_id, full_name, role, phone_number, email, salary, join_date, shift, password_hash)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """
        execute_query(query, (
            data["employee_id"], data["full_name"], data["role"], data["phone_number"],
            data["email"], data["salary"], data["join_date"], data["shift"], data["password_hash"]
        ))

    @staticmethod
    def get_employee(employee_id):
        return fetch_one("SELECT * FROM employee WHERE employee_id=%s", (employee_id,))

    @staticmethod
    def get_all_employees():
        return fetch_all("SELECT * FROM employee")

    @staticmethod
    def update_employee(employee_id, data):
        # Build query dynamically if password_hash is present
        if "password_hash" in data:
            query = """
            UPDATE employee
            SET full_name=%s, role=%s, phone_number=%s, email=%s, salary=%s, join_date=%s, shift=%s, password_hash=%s
            WHERE employee_id=%s
            """
            params = (
                data["full_name"], data["role"], data["phone_number"], data["email"],
                data["salary"], data["join_date"], data["shift"], data["password_hash"], employee_id
            )
        else:
            query = """
            UPDATE employee
            SET full_name=%s, role=%s, phone_number=%s, email=%s, salary=%s, join_date=%s, shift=%s
            WHERE employee_id=%s
            """
            params = (
                data["full_name"], data["role"], data["phone_number"], data["email"],
                data["salary"], data["join_date"], data["shift"], employee_id
            )
        execute_query(query, params)

    @staticmethod
    def delete_employee(employee_id):
        execute_query("DELETE FROM employee WHERE employee_id=%s", (employee_id,))
