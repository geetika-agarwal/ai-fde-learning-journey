from datetime import datetime
import json
from models.DayActivity import DayActivity

class DayItinerary:
    def __init__(self, planId, dayNumber, date, location, activityName, description, estimatedCost):
        self.planId = planId
        self.dayNumber = dayNumber
        self.date = datetime.strptime(date, "%d-%m-%Y")
        self.location = location
        self.activities = [DayActivity(activityName, description, estimatedCost).get_json()]

    def addActivity(self, activityName, description, estimatedCost):
        activity = DayActivity(activityName, description, estimatedCost)

        self.activities.append(activity.get_json())

    def getActivitiesJson(self):
        return {
            "plan_id": self.planId,
            "day_number": self.dayNumber,
            "date": str(self.date),
            "location": self.location,
            "activities": self.activities
        }