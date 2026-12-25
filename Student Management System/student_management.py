class Student:
    def __init__(self,name,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.marks=marks

    def calculate_percentage(self):
        return (self.marks/500 *100) 

    def calculate_grade(self):
        percentage=self.calculate_percentage() 

        if percentage >= 90:
            return "A+"
        elif percentage >=80:
            return "A"
        elif percentage >=70:
            return "B"
        elif percentage >=60:
            return "C"
        elif percentage >=50:
            return "D"
        else:
            return "F"  

    def display(self):
        print("Name=",self.name)
        print("Roll_No=",self.roll_no)
        print("Marks=",self.marks)
        print("Percenrage=",self.calculate_percentage())
        print("Grade=",self.calculate_grade())

class StudentManagement:
    def __init__(self):
        self.students=[]

    def add_student(self):
        name=input("Enter student name:")

        try:
            roll_no=int(input("Enter roll number:"))
            marks=int(input("Enter total marks out of 500:"))

            if marks < 0 or marks > 500:
                print("Invalid marks! Marks must be between 0 and 500.")
                return


            

          

            student=Student(name,roll_no,marks)

            self.students.append(student)
            print("Student added succesfully!")

        except ValueError:
            print("Please enter numbers only for roll number and marks.")





    def display_students(self):
        for student in self.students:
            student.display()
            print("-------------")

    def search_student(self):

        try:
            roll_no=int(input("Enter roll number to search:"))

            for student in self.students:
                if student.roll_no ==roll_no:
                    print("\nStudent found")
                    student.display()
                    return

            print("Student not found.") 

        except ValueError:
            print("Please enter a valid roll number.") 

    def delete_student(self):

        try:
            roll_no=int(input("Enter roll number to delete:"))

            for student in self.students:

                if student.roll_no == roll_no:
                    self.students.remove(student)
                    print("Student deleted successfully!")
                    return

            print("Student not found") 

        except ValueError:
            print("Please enter a valid roll number.") 

    def update_student(self):

        try:
            roll_no=int(input("Enter roll number to update:")) 

            for student in self.students:

                if student.roll_no  == roll_no:
                    print("Student found!")

                    new_name=input("Enter new name:") 
                    new_marks=int(input("Enter new marks out of 500:")) 

                    if new_marks < 0 or new_marks > 500:
                        print("Invalid marks! Marks must be between 0 to 500:")
                        return

                    student.name=new_name
                    student.marks=new_marks

                    print("Student updated successfully!")
                    return

            print("Student not found.")

        except ValueError:
            print("Please enter valid numbers")    


system=StudentManagement()

while True:

    print("\n=================================")
    print("   STUDENT MANAGEMENT SYSTEM")
    print("=================================")

    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice=input("Enter your choice:")

    if choice == "1":
        system.add_student()

    elif choice == "2":
        print("\n--All Students--") 
        system.display_students()

    elif choice == "3":
        system.search_student()

    elif choice == "4":
        system.update_student()

    elif choice == "5":
        system.delete_student()

    elif choice == "6":
        print("Thank you for using Student Management System!") 
        break

    else:
        print("Invalid choice! Please enter 1 to 6.")                 
           

            