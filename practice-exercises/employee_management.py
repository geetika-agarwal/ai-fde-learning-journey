class Employee:
    def __init__(self, name, role, skills):
        self.name = name
        self.role = role
        self.__skills = list(skills)

    def add_skill(self, skill):
        if skill not in self.__skills:
            self.__skills.append(skill)

    def display_details(self):
        print(f"{self.name} - {self.role} has the skills: {self.__skills}")

    def has_skill(self, skill):
        return skill in self.__skills

    def unique_skill_count(self):
        return (len(set(self.__skills)))

    def to_dict(self):
        return {
            "name": self.name,
            "role": self.role,
            "skills": self.__skills.copy()
        }

employee = Employee(
    "Alex",
    "Backend Developer",
    ["Python", "Node.js", "Python"]
)

employee.add_skill("LangChain")

print(employee.has_skill("Python"))
print(employee.unique_skill_count())