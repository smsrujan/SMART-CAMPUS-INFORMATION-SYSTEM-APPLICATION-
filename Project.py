import os
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ==============================
# GLOBAL DATA
# ==============================

students = {}
courses = ["Python", "AI", "Data Science", "Cyber Security", "Cloud Computing"]

DATA_FILE = "student_records.json"


# ==============================
# FILE MANAGEMENT FUNCTIONS
# ==============================

def load_data():
    global students

    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as file:
                students = json.load(file)
            print("\n Student records loaded successfully.")
        except Exception as e:
            print("Error loading file:", e)
    else:
        print("\n No previous records found. Starting fresh.")


def save_data():
    try:
        with open(DATA_FILE, "w") as file:
            json.dump(students, file, indent=4)
        print("\n Records saved successfully.")
    except Exception as e:
        print("Error saving file:", e)


# ==============================
# STUDENT REGISTRATION
# ==============================

def register_student():
    print("\n===== STUDENT REGISTRATION =====")

    sid = input("Enter Student ID: ")

    if sid in students:
        print(" Student already exists.")
        return

    name = input("Enter Student Name: ")
    age = int(input("Enter Age: "))
    dept = input("Enter Department: ")

    students[sid] = {
        "name": name,
        "age": age,
        "department": dept,
        "courses": [],
        "marks": [],
        "grade": "",
        "fee": 0
    }

    print(" Student registered successfully.")


# ==============================
# COURSE ENROLLMENT
# ==============================

def enroll_course():
    print("\n===== COURSE ENROLLMENT =====")

    sid = input("Enter Student ID: ")

    if sid not in students:
        print(" Student not found.")
        return

    print("\nAvailable Courses:")
    for i, c in enumerate(courses, start=1):
        print(f"{i}. {c}")

    choice = int(input("Select Course Number: "))

    if 1 <= choice <= len(courses):
        selected_course = courses[choice - 1]

        if selected_course not in students[sid]["courses"]:
            students[sid]["courses"].append(selected_course)
            print(" Course enrolled successfully.")
        else:
            print(" Course already enrolled.")
    else:
        print(" Invalid choice.")


# ==============================
# GRADE EVALUATION
# ==============================

def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 75:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 50:
        return "C"
    else:
        return "Fail"


def add_marks():
    print("\n===== ADD MARKS =====")

    sid = input("Enter Student ID: ")

    if sid not in students:
        print(" Student not found.")
        return

    n = int(input("How many subjects marks to enter? "))

    marks = []

    for i in range(n):
        mark = float(input(f"Enter mark {i+1}: "))
        marks.append(mark)

    avg = sum(marks) / len(marks)
    grade = calculate_grade(avg)

    students[sid]["marks"] = marks
    students[sid]["grade"] = grade

    print(f"\n Average Marks: {avg:.2f}")
    print(f" Grade: {grade}")


# ==============================
# FEE CALCULATION
# ==============================

def calculate_fee(course_count):
    base_fee = 5000
    course_fee = 2000

    total = base_fee + (course_count * course_fee)

    # Scholarship discount
    if course_count >= 4:
        total *= 0.9

    return total


def generate_fee():
    print("\n===== FEE CALCULATION =====")

    sid = input("Enter Student ID: ")

    if sid not in students:
        print(" Student not found.")
        return

    count = len(students[sid]["courses"])
    fee = calculate_fee(count)

    students[sid]["fee"] = fee

    print(f" Total Fee for {students[sid]['name']} = ₹{fee:.2f}")


# ==============================
# DISPLAY STUDENT RECORDS
# ==============================

def display_students():
    print("\n===== STUDENT RECORDS =====")

    if not students:
        print("No records found.")
        return

    for sid, data in students.items():
        print("\n--------------------------------")
        print("Student ID :", sid)
        print("Name       :", data["name"])
        print("Age        :", data["age"])
        print("Department :", data["department"])
        print("Courses    :", ", ".join(data["courses"]))
        print("Marks      :", data["marks"])
        print("Grade      :", data["grade"])
        print("Fee        : ₹", data["fee"])


# ==============================
# SEARCH STUDENT
# ==============================

def search_student():
    print("\n===== SEARCH STUDENT =====")

    keyword = input("Enter Student Name: ").lower()

    found = False

    for sid, data in students.items():
        if keyword in data["name"].lower():
            print("\nStudent Found:")
            print("ID:", sid)
            print("Name:", data["name"])
            print("Department:", data["department"])
            found = True

    if not found:
        print(" No student found.")


# ==============================
# SORT STUDENTS
# ==============================

def sort_students():
    print("\n===== SORT STUDENTS BY NAME =====")

    sorted_students = sorted(
        students.items(),
        key=lambda x: x[1]["name"]
    )

    for sid, data in sorted_students:
        print(f"{data['name']} ({sid})")


# ==============================
# DIRECTORY SCANNING
# ==============================

def scan_directory():
    print("\n===== DIRECTORY SCANNING =====")

    path = input("Enter directory path: ")

    try:
        files = os.listdir(path)

        print("\n Files and Folders:")
        for f in files:
            print(f)

    except FileNotFoundError:
        print(" Directory not found.")

    except PermissionError:
        print(" Permission denied.")

    except Exception as e:
        print("Error:", e)


# ==============================
# ANALYTICS USING NUMPY/PANDAS
# ==============================

def performance_analytics():
    print("\n===== STUDENT PERFORMANCE ANALYTICS =====")

    if not students:
        print("No student data available.")
        return

    names = []
    averages = []

    for sid, data in students.items():
        if data["marks"]:
            names.append(data["name"])
            averages.append(np.mean(data["marks"]))

    if not averages:
        print("No marks data available.")
        return

    # NumPy Analysis
    avg_marks = np.mean(averages)
    highest = np.max(averages)
    lowest = np.min(averages)

    print(f"\n Overall Average: {avg_marks:.2f}")
    print(f" Highest Average: {highest:.2f}")
    print(f" Lowest Average : {lowest:.2f}")

    # Pandas DataFrame
    df = pd.DataFrame({
        "Student": names,
        "Average Marks": averages
    })

    print("\n===== PERFORMANCE TABLE =====")
    print(df)

    # Matplotlib Graph
    plt.figure(figsize=(8, 5))
    plt.bar(names, averages)

    plt.title("Student Performance Analysis")
    plt.xlabel("Students")
    plt.ylabel("Average Marks")

    plt.xticks(rotation=20)

    plt.tight_layout()
    plt.show()


# ==============================
# MAIN MENU
# ==============================

def menu():
    load_data()

    while True:
        print("\n")
        print("===================================")
        print(" SMART CAMPUS INFORMATION SYSTEM ")
        print("===================================")

        print("1. Register Student")
        print("2. Enroll Course")
        print("3. Add Marks & Grade Evaluation")
        print("4. Fee Calculation")
        print("5. Display Student Records")
        print("6. Search Student")
        print("7. Sort Students")
        print("8. Save Records")
        print("9. Directory Scanning")
        print("10. Performance Analytics")
        print("11. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            register_student()

        elif choice == "2":
            enroll_course()

        elif choice == "3":
            add_marks()

        elif choice == "4":
            generate_fee()

        elif choice == "5":
            display_students()

        elif choice == "6":
            search_student()

        elif choice == "7":
            sort_students()

        elif choice == "8":
            save_data()

        elif choice == "9":
            scan_directory()

        elif choice == "10":
            performance_analytics()

        elif choice == "11":
            save_data()
            print("\n Exiting Smart Campus System...")
            break

        else:
            print(" Invalid choice. Try again.")


# ==============================
# PROGRAM START
# ==============================

if __name__ == "__main__":
    menu()
