#Q1] Store and Process Student or Employee Records
students = [
    {"id": 101, "name": "Sakshi", "marks": 85},
    {"id": 102, "name": "Rahul", "marks": 75},
    {"id": 103, "name": "Amit", "marks": 90}
]

for student in students:
    print(student)

#Q2] Search for a Record by ID or Name
students = [
    {"id": 101, "name": "Sakshi", "marks": 85},
    {"id": 102, "name": "Rahul", "marks": 75},
    {"id": 103, "name": "Amit", "marks": 90}
]

search = input("Enter student name: ")

found = False

for student in students:
    if student["name"].lower() == search.lower():
        print(student)
        found = True

if not found:
    print("Student not found") 

#Q3] Sort Records by Name or Marks
students = [
    {"id": 101, "name": "Sakshi", "marks": 85},
    {"id": 102, "name": "Rahul", "marks": 75},
    {"id": 103, "name": "Amit", "marks": 90}
]

students.sort(key=lambda x: x["name"])

print(students)      

#Q4] Handle Invalid Input Using Exception Handling
try:
    marks = int(input("Enter marks: "))
    print("Marks:", marks)

except ValueError:
    print("Please enter a valid number")

#Q5] Practice Lists and Dictionaries
student = {
    "id": 101,
    "name": "Sakshi",
    "marks": 85
}

print("Student ID:", student["id"])
print("Student Name:", student["name"])
print("Student Marks:", student["marks"])    

#Q6] Read and Write Data Using Files
#A) Write Data into a File 
file = open("students.txt", "w")

file.write("101, Sakshi, 85\n")
file.write("102, Rahul, 75\n")

file.close()

print("Data written successfully")   

#B) Read Data from a File
file = open("students.txt", "r")

data = file.read()

print(data)

file.close()

