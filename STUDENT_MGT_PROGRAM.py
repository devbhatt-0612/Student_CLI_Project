student = {}
class Student:
    num_student = 0
    def __init__(self,roll, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade
        self.roll = roll
        Student.num_student += 1

def add_student():
    roll = int(input("Enter student's roll no: "))

    if roll in student:
        print(f"A student with this roll no {roll}, Already exist!")
    else:
        name = input("Enter name of the Student: ")
        age = int(input("Enter age of the Student: "))
        grade = input("Enter the Grade of the Student: ")

        student[roll] = Student(roll, name, age, grade)

        print("Student Added Successfully")
        print(f"There are {Student.num_student} students added!!")

def display():
    if len(student) == 0:
        print("No student Found!")
    else:
        student_rec = int(input("Enter student's roll no : "))
        if student_rec not in student:
            print(f"No student with {student_rec} Roll no Found!")
        else:
            s = student[student_rec]
            print(f"Roll: {s.roll} | Name: {s.name} | Age: {s.age} | Grade: {s.grade}")


def update():
    update_data = int(input("Enter the Student's roll_no: "))
    if update_data not in student:
        print("No student Record Found!!")
    else:
        s = student[update_data]
        print(f"Current Details => Roll: {s.roll} | Name: {s.name} | Age: {s.age} | Grade: {s.grade}")
        print()
        print("What do you want to update?")
        print("1. Name")
        print("2. Age")
        print("3. Grade")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            new_name = input("Enter new name: ")
            s.name = new_name
            print("Name updated successfully!")

        elif choice == 2:
            new_age = int(input("Enter new age: "))
            s.age = new_age
            print("Age updated successfully!")

        elif choice == 3:
            new_grade = input("Enter new grade: ")
            s.grade = new_grade
            print("Grade updated successfully!")

        else:
            print("Invalid choice!")

        print()
        print(f"Updated Details => Roll: {s.roll} | Name: {s.name} | Age: {s.age} | Grade: {s.grade}")


def remove_student():
    roll = int(input("Enter the Student's Roll no. : "))

    if roll not in student:
        print("Student not found!")
    else:
        student.pop(roll)
        print("Student Removed Successfully")
        Student.num_student -= 1
        print(f"There are {Student.num_student} Students Remaining!!")

running = True

while True:
    print("==== STUDENT'S RECORD BOOK ====")
    print('''1.Add Student
2. View Student's Record
3.Remove Student
4. update student
5.Exit the Record Book!!''')

    ch = int(input("Enter your Choice: "))

    if ch == 1:
        add_student()
    elif ch == 2:
        display()
    elif ch == 3:
        remove_student()
    elif ch == 4:
        update()

    elif ch == 5:
        running = False
        print("Thanks For Using!!")
        break

    else:
        print("Invalid choice")

