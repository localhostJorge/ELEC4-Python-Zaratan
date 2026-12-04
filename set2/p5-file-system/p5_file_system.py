"""
Name: RJ Joshua C. Zaratan
Section: IV-BSIT B
Activity: ELEC 4 - P5
Date: December 4, 2026
"""


def load_records():
    records = []

    try:
        with open("students.txt", "r") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 4:
                    student = {
                        "id": data[0],
                        "name": data[1],
                        "course": data[2],
                        "average": data[3]
                    }
                    records.append(student)

    except FileNotFoundError:
        return []

    return records


def save_records(records):
    with open("students.txt", "w") as file:
        for student in records:
            line = (
                student["id"] + "|" +
                student["name"] + "|" +
                student["course"] + "|" +
                student["average"] + "\n"
            )
            file.write(line)


def add_student(records):
    print("\n===== ADD STUDENT =====")

    student_id = input("Enter Student ID: ")

    for student in records:
        if student["id"] == student_id:
            print("Student ID already exists.")
            return

    name = input("Enter Full Name: ")
    course = input("Enter Course/Section: ")

    try:
        average = float(input("Enter General Average: "))

        if average < 0 or average > 100:
            print("Average must be from 0 to 100.")
            return

    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    student = {
        "id": student_id,
        "name": name,
        "course": course,
        "average": str(average)
    }

    records.append(student)
    save_records(records)

    print("Student record saved successfully!")


def display_students(records):
    print("\n===== STUDENT RECORDS =====")

    if len(records) == 0:
        print("No student records found.")
        return

    for student in records:
        print("-------------------------")
        print("Student ID:", student["id"])
        print("Full Name:", student["name"])
        print("Course/Section:", student["course"])
        print("General Average:", student["average"])


def search_student(records):
    print("\n===== SEARCH STUDENT =====")

    student_id = input("Enter Student ID to search: ")

    for student in records:
        if student["id"] == student_id:
            print("\nStudent Found!")
            print("Student ID:", student["id"])
            print("Full Name:", student["name"])
            print("Course/Section:", student["course"])
            print("General Average:", student["average"])
            return

    print("Student not found.")


def update_student(records):
    print("\n===== UPDATE STUDENT =====")

    student_id = input("Enter Student ID to update: ")

    for student in records:
        if student["id"] == student_id:
            print("Student found. Enter new information.")

            name = input("Enter New Full Name: ")
            course = input("Enter New Course/Section: ")

            try:
                average = float(input("Enter New General Average: "))

                if average < 0 or average > 100:
                    print("Average must be from 0 to 100.")
                    return

            except ValueError:
                print("Invalid input. Please enter a number.")
                return

            student["name"] = name
            student["course"] = course
            student["average"] = str(average)

            save_records(records)

            print("Student record updated successfully!")
            return

    print("Student not found.")


def main():
    records = load_records()

    while True:
        print("\n===== STUDENT INFORMATION SYSTEM =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student by ID")
        print("4. Update Student Information")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(records)

        elif choice == "2":
            display_students(records)

        elif choice == "3":
            search_student(records)

        elif choice == "4":
            update_student(records)

        elif choice == "5":
            print("Program closed.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
