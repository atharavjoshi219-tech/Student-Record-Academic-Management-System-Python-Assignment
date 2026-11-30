# Student Record and Academic Management System

students = []

# Function to calculate average marks
def calculate_average(marks):
    return sum(marks) / len(marks)


# Function to calculate grade
def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


# Function to find student
def find_student(roll_number):
    for student in students:
        if student["roll_number"] == roll_number:
            return student
    return None


# Function to add student
def add_student():
    roll = input("Enter Roll Number: ").strip()

    if not roll:
        print("Roll number cannot be empty.")
        return

    if find_student(roll):
        print("Duplicate Record! Student already exists.")
        return

    name = input("Enter Student Name: ")
    department = input("Enter Department: ")
    semester = input("Enter Semester: ")

    try:
        count = int(input("Enter Number of Subjects: "))

        if count <= 0:
            print("Enter at least one subject.")
            return

        subjects = []
        marks = []

        for i in range(count):
            subject = input("Enter Subject Name: ")
            mark = float(input("Enter Marks (0-100): "))

            if not subject.strip() or mark < 0 or mark > 100:
                print("Invalid subject or marks.")
                return

            subjects.append(subject)
            marks.append(mark)

        attendance = float(input("Enter Attendance (%): "))

        if attendance < 0 or attendance > 100:
            print("Invalid attendance percentage.")
            return

    except ValueError:
        print("Please enter valid numerical values.")
        return

    student = {
        "roll_number": roll,
        "name": name,
        "department": department,
        "semester": semester,
        "subjects": subjects,
        "marks": marks,
        "attendance": attendance
    }

    students.append(student)
    print("Student Added Successfully!")


# Function to display one student
def display_student(student):
    average = calculate_average(student["marks"])
    grade = calculate_grade(average)

    print("\n------ STUDENT RECORD ------")
    print("Roll Number:", student["roll_number"])
    print("Name:", student["name"])
    print("Department:", student["department"])
    print("Semester:", student["semester"])
    print("Subjects:", student["subjects"])
    print("Marks:", student["marks"])
    print("Attendance:", student["attendance"], "%")
    print("Average Marks:", round(average, 2))
    print("Grade:", grade)


# Function to display all students
def display_all():
    if len(students) == 0:
        print("No Student Records Available.")
    else:
        for student in students:
            display_student(student)


# Function to search student
def search_student():
    roll = input("Enter Roll Number to Search: ").strip()

    student = find_student(roll)

    if student:
        display_student(student)
    else:
        print("Student Not Found.")


# Function to calculate average and grade
def show_average_grade():
    roll = input("Enter Roll Number: ").strip()

    student = find_student(roll)

    if student:
        average = calculate_average(student["marks"])
        grade = calculate_grade(average)

        print("Average Marks:", round(average, 2))
        print("Grade:", grade)
    else:
        print("Student Not Found.")


# Main menu
def main():

    while True:
        print("\n================================")
        print(" STUDENT RECORD MANAGEMENT SYSTEM")
        print("================================")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Calculate Average and Grade")
        print("5. Show Total Students")
        print("6. Exit")

        choice = input("Enter Your Choice (1-6): ")

        if choice == "1":
            add_student()

        elif choice == "2":
            display_all()

        elif choice == "3":
            search_student()

        elif choice == "4":
            show_average_grade()

        elif choice == "5":
            print("Total Students:", len(students))

        elif choice == "6":
            print("Thank You! Exiting the System.")
            break

        else:
            print("Invalid Choice! Please Try Again.")


# Run the program
if __name__ == "__main__":
    main()