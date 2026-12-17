from dataclasses import dataclass

@dataclass
class Student:
    name: str
    age: int

s1 = Student("Ravi", 20)

print(s1.name)
print(s1.age)