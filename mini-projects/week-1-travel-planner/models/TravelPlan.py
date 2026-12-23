import uuid
from datetime import datetime

class TravelPlan:
    def __init__(self, trip_name, destination, start_date, end_date, total_budget, currency="INR"):
        self.planId = str(uuid.uuid4())
        self.trip_name = trip_name
        self.destination = destination
        self.start_date = datetime.strptime(start_date, "%d-%m-%Y")
        self.end_date = datetime.strptime(end_date, "%d-%m-%Y")
        self.total_budget = total_budget
        self.currency = currency
        self.total_number_of_days = (self.end_date - self.start_date).days

    def get_json(self):
        return {
            "plan_id": self.planId,
            "trip_name": self.trip_name,
            "destination": self.destination,
            "start_date": str(self.start_date),
            "end_date": str(self.end_date),
            "total_budget": self.total_budget,
            "currency": self.currency,
            "total_number_of_days": self.total_number_of_days
        }