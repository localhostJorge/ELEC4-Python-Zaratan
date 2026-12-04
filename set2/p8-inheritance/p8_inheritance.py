
"""
Name: RJ Joshua C. Zaratan
Section: IV-BSIT B
Activity: ELEC 4 - P8
Date: December 5, 2026
"""


# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print("Hello! My name is", self.name)
        print("Age:", self.age)


# Student inherits from Person
class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    # Override the introduce() method
    def introduce(self):
        print("\n===== STUDENT INTRODUCTION =====")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)


# Teacher inherits from Person
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    # Override the introduce() method
    def introduce(self):
        print("\n===== TEACHER INTRODUCTION =====")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Subject:", self.subject)


def main():
    student = Student("RJ Joshua C. Zaratan", 21, "BSIT")
    teacher = Teacher("Juan Dela Cruz", 35, "Python Programming")

    # Different objects are stored in one list
    people = [student, teacher]

    print("===== INHERITANCE AND POLYMORPHISM =====")

    # Polymorphism: the same method produces different outputs
    for person in people:
        person.introduce()


if __name__ == "__main__":
    main()


# Explanation:
# Inheritance allows Student and Teacher to use the attributes of Person.
# The super() function calls the constructor of the parent class.
# Both child classes override the introduce() method with their own output.
# Polymorphism allows different objects to use the same method in different ways.
