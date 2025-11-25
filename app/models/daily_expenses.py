from app.db import execute_query, fetch_one, fetch_all, get_connection

class DailyExpense:
    def __init__(self, dailyexpense_id, date, amount, type, payment_mode, description, category, recorded_by):
        self.dailyexpense_id = dailyexpense_id
        self.date = date
        self.amount = amount
        self.type = type
        self.payment_mode = payment_mode
        self.description = description
        self.category = category
        self.recorded_by = recorded_by
        

    @staticmethod
    def get_all():
        results = fetch_all("SELECT * FROM daily_expenses")
        return [DailyExpense(r['dailyexpense_id'], r['date'], r['amount'], r['type'], r['payment_mode'], r['description'], r['category'], r['recorded_by']) for r in results]

    def create_daily_expense(data):
        query = """
        INSERT INTO daily_expenses (dailyexpense_id, date, amount, type, payment_mode, description, category, recorded_by)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
        """
        execute_query(query, (
            data["dailyexpense_id"], data["date"], data["amount"], data["type"],
            data["payment_mode"], data["description"], data["category"], data["recorded_by"]
        ))

    def get_daily_expense(dailyexpense_id):
        return fetch_one("SELECT * FROM daily_expenses WHERE dailyexpense_id=%s", (dailyexpense_id,))

    def get_all_daily_expenses():
        return fetch_all("SELECT * FROM daily_expenses")

    def update_daily_expense(dailyexpense_id, data):
        query = """
        UPDATE daily_expenses
        SET date=%s, amount=%s, type=%s, payment_mode=%s, description=%s, category=%s, recorded_by=%s
        WHERE dailyexpense_id=%s
        """
        execute_query(query, (
            data["date"], data["amount"], data["type"], data["payment_mode"],
            data["description"], data["category"], data["recorded_by"], dailyexpense_id
        ))

    def delete_daily_expense(dailyexpense_id):
        execute_query("DELETE FROM daily_expenses WHERE dailyexpense_id=%s", (dailyexpense_id,))

