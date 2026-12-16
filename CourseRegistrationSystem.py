import csv
import os
from abc import ABC, abstractmethod

#AbstractBaseClass
class Record(ABC):
    @abstractmethod
    def display(self):
        pass

#StudentClass
class Student(Record):
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
    def display(self):
        print(f"Student ID: {self.student_id}, Name: {self.name}")

#CourseClass
class Course(Record):
    def __init__(self, course_id, course_name):
        self.course_id = course_id
        self.course_name = course_name
    def display(self):
        print(f"Course ID: {self.course_id}, Course Name: {self.course_name}")

#CourseRegistrationSystem
class CourseRegistration:
    def __init__(self):
        self.students = {}
        self.courses = {}
        self.registrations = []

        self.load_data()

    #Load data from CSV files
    def load_data(self):
        if os.path.exists("students.csv"):
            with open("students.csv", "r", newline="") as file:
                for row in csv.reader(file):
                    if len(row) == 2:
                        self.students[row[0]] = Student(row[0], row[1])

        if os.path.exists("courses.csv"):
            with open("courses.csv", "r", newline="") as file:
                for row in csv.reader(file):
                    if len(row) == 2:
                        self.courses[row[0]] = Course(row[0], row[1])

        if os.path.exists("registrations.csv"):
            with open("registrations.csv", "r", newline="") as file:
                self.registrations = list(csv.reader(file))

    #Save data to CSV files
    def save_data(self):
        with open("students.csv", "w", newline="") as file:
            writer = csv.writer(file)
            for student in self.students.values():
                writer.writerow([student.student_id, student.name])

        with open("courses.csv", "w", newline="") as file:
            writer = csv.writer(file)
            for course in self.courses.values():
                writer.writerow([course.course_id, course.course_name])

        with open("registrations.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(self.registrations)

    #AddStudent
    def add_student(self):
        student_id = input("Enter Student ID: ")
        name = input("Enter Student Name: ")

        if not student_id or not name:
            raise ValueError("Fields cannot be empty.")

        if student_id in self.students:
            print("Student ID already exists!")
            return

        self.students[student_id] = Student(student_id, name)
        self.save_data()
        print("Student added successfully!")

    #AddCourse
    def add_course(self):
        course_id = input("Enter Course ID: ")
        course_name = input("Enter Course Name: ")

        if not course_id or not course_name:
            raise ValueError("Fields cannot be empty.")

        if course_id in self.courses:
            print("Course ID already exists!")
            return

        self.courses[course_id] = Course(course_id, course_name)
        self.save_data()
        print("Course added successfully!")

    #RegisterStudent
    def register_student(self):
        student_id = input("Enter Student ID: ")
        course_id = input("Enter Course ID: ")

        if student_id not in self.students:
            print("Student not found!")
        elif course_id not in self.courses:
            print("Course not found!")
        elif [student_id, course_id] in self.registrations:
            print("Student is already registered!")
        else:
            self.registrations.append([student_id, course_id])
            self.save_data()
            print("Student registered successfully!")

    #DropCourse
    def drop_course(self):
        student_id = input("Enter Student ID: ")
        course_id = input("Enter Course ID: ")

        if [student_id, course_id] in self.registrations:
            self.registrations.remove([student_id, course_id])
            self.save_data()
            print("Course dropped successfully!")
        else:
            print("Registration not found!")

    #DisplayStudents
    def display_students(self):
        print("\nSTUDENTS")
        if not self.students:
            print("No students found.")
        for student in self.students.values():
            student.display()

    #DisplayCourses
    def display_courses(self):
        print("\nCOURSES")
        if not self.courses:
            print("No courses found.")
        for course in self.courses.values():
            course.display()

    #DisplayRegistrations
    def display_registrations(self):
        print("\nREGISTRATION DETAILS")

        if not self.registrations:
            print("No registrations found.")

        for student_id, course_id in self.registrations:
            student = self.students.get(student_id)
            course = self.courses.get(course_id)

            if student and course:
                print(f"Student: {student.name} | Course: {course.course_name}")

#MainProgram
system = CourseRegistration()

while True:
    print("\nCOURSE REGISTRATION SYSTEM")
    print("1. Add Student")
    print("2. Add Course")
    print("3. Register Student for Course")
    print("4. Drop Course")
    print("5. Display Students")
    print("6. Display Courses")
    print("7. Display Registrations")
    print("8. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            system.add_student()
        elif choice == 2:
            system.add_course()
        elif choice == 3:
            system.register_student()
        elif choice == 4:
            system.drop_course()
        elif choice == 5:
            system.display_students()
        elif choice == 6:
            system.display_courses()
        elif choice == 7:
            system.display_registrations()
        elif choice == 8:
            system.save_data()
            print("Data saved. Thank you!")
            break
        else:
            print("Invalid choice! Please try again.")

    except ValueError:
        print("Please enter a valid number.")