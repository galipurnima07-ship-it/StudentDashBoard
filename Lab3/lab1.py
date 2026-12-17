from dataclasses import dataclass

@dataclass
class Student:
    name: str
    roll_no: int

@dataclass
class Subject:
    name: str
    marks: int

@dataclass
class Teacher:
    name: str
    subject: str

@dataclass
class Attendance:
    student_name: str
    percentage: int

s1 = Student("Ravi", 101)
s2 = Subject("Python", 85)
s3 = Teacher("John", "Java")
s4 = Attendance("Ravi", 90)

print(s1)
print(s2)
print(s3)
print(s4)