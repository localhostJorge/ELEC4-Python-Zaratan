
"""
Name: RJ Joshua C. Zaratan
Section: IV-BSIT B
Activity: ELEC 4 - P7
Date: December 5, 2026
"""


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = grade  # Private attribute

    def get_grade(self):
        return self.__grade

    def set_grade(self, new_grade):
        if 0 <= new_grade <= 100:
            self.__grade = new_grade
            print("Grade updated successfully!")
        else:
            print("Invalid grade. Please enter 0 to 100.")

    def display_info(self):
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Grade:", self.__grade)


class Subject:
    def __init__(self, subject_name):
        self.subject_name = subject_name

    def display_subject(self):
        print("Subject:", self.subject_name)


class Section:
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print("\n===== SECTION:", self.section_name, "=====")
        for student in self.students:
            student.display_info()
            print("-------------------------")


def main():
    section = Section("IV-BSIT B")
    subject = Subject("Python Programming")

    student1 = Student("23-LN-5096", "RJ Joshua C. Zaratan", 90)
    student2 = Student("23-LN-2071", "Juan Dela Cruz", 88)
    student3 = Student("23-LN-4050", "Micheal V. Palmero", 85)

    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    print("===== STUDENT MANAGEMENT SYSTEM =====")
    subject.display_subject()

    print("\nUpdating student grade...")
    student2.set_grade(92)
    student3.set_grade(105)

    section.display_students()


if __name__ == "__main__":
    main()
