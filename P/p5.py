# p5 JSON and Pickle Serialization

# 1. JSON Serialization
import json
student = {
    "name":"Akash",
    "age":21,
    "marks":85
    }
with open("student.json","w") as file:
    json.dump(student,file,indent=4)
print("data saved")
with open("student.json","r") as file:
    student = json.load(file)
    print(student)
print("Name:",student["name"],"\n","Age:",student["age"],"\n","marks:",student["marks"])
print("loaded")

# 2. Pickle Serialization
import pickle

marks = {"Python": 88, "Maths": 79, "Statistics": 91}

with open("marks.pkl", "wb") as file:
    pickle.dump(marks, file)
print("Data serialized using pickle")

with open("marks.pkl", "rb") as file:
    data = pickle.load(file)

print("Loaded data:", data)
print("Type:", type(data))
