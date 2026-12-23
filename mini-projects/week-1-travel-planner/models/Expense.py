from datetime import datetime
import uuid

class Expense:
    def __init__(self, planId, category, description, amount, date):
        self.planId = planId
        self.expenseId = str(uuid.uuid4())
        self.category = category
        self.description = description
        self.amount = amount
        self.date = datetime.strptime(date, "%d-%m-%Y")

    def get_json(self):
        return {
            "plan_id": self.planId,
            "expense_id": self.expenseId,
            "category": self.category,
            "description": self.description,
            "amount": self.amount,
            "date": str(self.date)
        }