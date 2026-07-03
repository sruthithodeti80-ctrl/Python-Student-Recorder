import re
import os

FILE_NAME = "students.txt"

# Add Student
def add_student():
    try:
        student_id = input("Enter Student ID: ")

        name = input("Enter Name: ")
        if not re.fullmatch(r"[A-Za-z ]+", name):
            print("Invalid Name!")
            return

        email = input("Enter Email: ")
        if not re.fullmatch(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$", email):
            print("Invalid Email!")
            return

        phone = input("Enter Phone Number: ")
        if not re.fullmatch(r"^[6-9]\d{9}$", phone):
            print("Invalid Phone Number!")
            return

        course = input("Enter Course: ")

        with open(FILE_NAME, "a") as file:
            file.write(f"{student_id},{name},{email},{phone},{course}\n")

        print("Student Added Successfully!")

    except Exception as e:
        print("Error:", e)


# Display Students
def display_students():
    try:
        if not os.path.exists(FILE_NAME):
            print("No student records found!")
            return

        with open(FILE_NAME, "r") as file:
            records = file.readlines()

        if not records:
            print("No records available!")
            return

        print("\n------ STUDENT RECORDS ------")
        print("ID\tName\tEmail\t\t\tPhone\t\tCourse")

        for record in records:
            data = record.strip().split(",")
            print(f"{data[0]}\t{data[1]}\t{data[2]}\t{data[3]}\t{data[4]}")

    except Exception as e:
        print("Error:", e)


# Search Student
def search_student():
    try:
        sid = input("Enter Student ID to Search: ")

        found = False

        with open(FILE_NAME, "r") as file:
            for line in file:
                data = line.strip().split(",")

                if data[0] == sid:
                    print("\nStudent Found")
                    print("ID:", data[0])
                    print("Name:", data[1])
                    print("Email:", data[2])
                    print("Phone:", data[3])
                    print("Course:", data[4])
                    found = True
                    break

        if not found:
            print("Student Not Found!")

    except FileNotFoundError:
        print("No records found!")

    except Exception as e:
        print("Error:", e)


# Delete Student
def delete_student():
    try:
        sid = input("Enter Student ID to Delete: ")

        found = False

        with open(FILE_NAME, "r") as file:
            records = file.readlines()

        with open(FILE_NAME, "w") as file:
            for line in records:
                data = line.strip().split(",")

                if data[0] != sid:
                    file.write(line)
                else:
                    found = True

        if found:
            print("Student Deleted Successfully!")
        else:
            print("Student ID Not Found!")

    except FileNotFoundError:
        print("No records found!")

    except Exception as e:
        print("Error:", e)


# Update Student
def update_student():
    try:
        sid = input("Enter Student ID to Update: ")

        found = False

        with open(FILE_NAME, "r") as file:
            records = file.readlines()

        with open(FILE_NAME, "w") as file:
            for line in records:
                data = line.strip().split(",")

                if data[0] == sid:
                    found = True

                    print("Enter New Details")

                    name = input("Name: ")
                    email = input("Email: ")
                    phone = input("Phone: ")
                    course = input("Course: ")

                    file.write(f"{sid},{name},{email},{phone},{course}\n")

                else:
                    file.write(line)

        if found:
            print("Student Updated Successfully!")
        else:
            print("Student Not Found!")

    except FileNotFoundError:
        print("No records found!")

    except Exception as e:
        print("Error:", e)


# Main Menu
while True:

    print("\n")
    print("===== STUDENT REPORT MANAGER =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Update Student")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        update_student()

    elif choice == "6":
        print("Program Exited Successfully!")
        break

    else:
        print("Invalid Choice!")
