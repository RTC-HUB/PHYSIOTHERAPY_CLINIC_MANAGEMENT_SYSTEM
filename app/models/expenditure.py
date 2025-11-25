from app.db import execute_query, fetch_one, fetch_all
from app.db import get_connection

class Expenditure:
    def __init__(self, expense_id, description, amount, date, category, paid_to):
        self.expense_id = expense_id
        self.description = description
        self.amount = amount
        self.date = date
        self.category = category
        self.paid_to = paid_to
        

    @staticmethod
    def get_all():
        results = fetch_all("SELECT * FROM expenditure")
        return [Expenditure(r['expense_id'], r['description'], r['amount'], r['date'], r['category'], r['paid_to']) for r in results]

    def create_expenditure(data):
        query = """
        INSERT INTO expenditure (expense_id, description, amount, date, category, paid_to)
        VALUES (%s,%s,%s,%s,%s,%s)
        """
        execute_query(query, (
            data["expense_id"], data["description"], data["amount"], data["date"],
            data["category"], data["paid_to"]
        ))

    def get_expenditure(expense_id):
        return fetch_one("SELECT * FROM expenditure WHERE expense_id=%s", (expense_id,))

    def get_all_expenditures():
        return fetch_all("SELECT * FROM expenditure")

    def update_expenditure(expense_id, data):
        query = """
        UPDATE expenditure
        SET description=%s, amount=%s, date=%s, category=%s, paid_to=%s
        WHERE expense_id=%s
        """
        execute_query(query, (
            data["description"], data["amount"], data["date"], data["category"],
            data["paid_to"], expense_id
        ))

    def delete_expenditure(expense_id):
        execute_query("DELETE FROM expenditure WHERE expense_id=%s", (expense_id,))

