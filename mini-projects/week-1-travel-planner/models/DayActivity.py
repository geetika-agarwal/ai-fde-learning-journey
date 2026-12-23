class DayActivity:
    def __init__(self, name, description, estimatedCost):
        self.name = name
        self.description = description
        self.estimatedCost = estimatedCost

    def get_json(self):
        return {
            "name": self.name,
            "description": self.description,
            "estimated_cost": self.estimatedCost
        }