class Student:
    def __init__(self, student_id, student_name, email, grades=None, courses=None):
        self.student_id = student_id
        self.student_name = student_name
        self.email = email
        self.grades = grades if grades is not None else {}
        self.courses = courses if courses is not None else []

    def __str__(self):
        return f"ID: {self.student_id}, Name: {self.student_name}, Email: {self.email}, Courses: {self.courses}, Grades: {self.grades}"

    def calculate_gpa(self):
        if not self.grades:
            return 0.0
        total = sum(self.grades.values())
        return round(total / len(self.grades), 2)


class StudentRecords:
    def __init__(self):
        self.students = []

    def add_student(self):
        student_id = input("Enter Student ID: ")
        for s in self.students:
            if s.student_id == student_id:
                print("Student already exists.")
                return

        student_name = input("Enter Student Name: ")
        email = input("Enter Student Email: ")

        courses, grades = [], {}
        if input("Add courses? (y/n): ").lower() == "y":
            while True:
                course = input("Enter course (or 'done' to stop): ")
                if course.lower() == "done":
                    break
                courses.append(course)
                grade = float(input(f"Enter grade for {course}: "))
                grades[course] = grade

        student = Student(student_id, student_name, email, grades, courses)
        self.students.append(student)
        print("Student added successfully.")

    def update_student(self):
        student_id = input("Enter Student ID to update: ")
        for s in self.students:
            if s.student_id == student_id:
                new_email = input("Enter new email (press Enter to skip): ")
                if new_email:
                    s.email = new_email

                if input("Add/Update grades? (y/n): ").lower() == "y":
                    while True:
                        course = input("Enter course (or 'done' to stop): ")
                        if course.lower() == "done":
                            break
                        grade = float(input(f"Enter grade for {course}: "))
                        s.grades[course] = grade
                        if course not in s.courses:
                            s.courses.append(course)

                print("Student updated successfully.")
                return
        print("Student not found.")

    def delete_student(self):
        student_id = input("Enter Student ID to delete: ")
        for s in self.students:
            if s.student_id == student_id:
                self.students.remove(s)
                print("Student deleted successfully.")
                return
        print("Student not found.")

    def enroll_in_course(self):
        student_id = input("Enter Student ID: ")
        for s in self.students:
            if s.student_id == student_id:
                course = input("Enter course name: ")
                if course not in s.courses:
                    s.courses.append(course)
                    print(f"{s.student_name} enrolled in {course}.")
                else:
                    print(f"{s.student_name} is already enrolled in {course}.")
                return
        print("Student not found.")

    def search_by_id(self):
        student_id = input("Enter Student ID: ")
        for s in self.students:
            if s.student_id == student_id:
                print(s)
                print(f"GPA: {s.calculate_gpa()}")
                return
        print("Student not found.")

    def search_by_name(self):
        name = input("Enter name (or part of it): ")
        found = [s for s in self.students if name.lower() in s.student_name.lower()]
        if found:
            for s in found:
                print(s)
        else:
            print("No students found.")

    def show_all_students(self):
        if not self.students:
            print("No students in record.")
            return
        for s in self.students:
            print(s)


def main():
    records = StudentRecords()
    while True:
        print("\n=== STUDENT RECORD SYSTEM ===")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. Enroll in Course")
        print("5. Search Student by ID")
        print("6. Search Student by Name")
        print("7. Show All Students")
        print("8. Exit")

        choice = input("Enter choice: ")
        if choice == "1":
            records.add_student()
        elif choice == "2":
            records.update_student()
        elif choice == "3":
            records.delete_student()
        elif choice == "4":
            records.enroll_in_course()
        elif choice == "5":
            records.search_by_id()
        elif choice == "6":
            records.search_by_name()
        elif choice == "7":
            records.show_all_students()
        elif choice == "8":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()