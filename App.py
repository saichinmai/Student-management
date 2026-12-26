
import yaml

with open("students.yaml", "r") as file:
    data = yaml.safe_load(file)

print("STUDENT MANAGEMENT SYSTEM")
print("-------------------------")

for student in data["students"]:
    print("Name:", student["name"])
    print("Age:", student["age"])
    print("Course:", student["course"])
    print("Skills:", ", ".join(student["skills"]))
    print("-------------------------")
