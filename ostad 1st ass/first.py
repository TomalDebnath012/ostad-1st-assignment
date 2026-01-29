import os
FILE_NAME="students.csv"
def load_students():
    students=[]
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME,"r") as f:
            for line in f:
                name,roll,email,dept=line.strip().split(",")
                students.append({"name":name,"roll":int(roll),"email":email,"dept":dept})
    return students
def save_students(students):
    with open(FILE_NAME,"w") as f:
        for s in students:
            f.write(s["name"]+","+str(s["roll"])+","+s["email"]+","+s["dept"]+"\n")
def add_student(students):
    try:
        name=input("Enter student name: ").strip()
        if not name:
            print("Name cannot be empty");return
        roll=int(input("Enter roll number: "))
        for s in students:
            if s["roll"]==roll:
                print("Roll number already exists");return
        email=input("Enter email: ").strip()
        dept=input("Enter department: ").strip()
        students.append({"name":name,"roll":roll,"email":email,"dept":dept})
        save_students(students)
        print("Student added successfully")
    except ValueError:
        print("Roll number must be an integer")
def view_students(students):
    if not students:
        print("No student records found");return
    print("All Students")
    for i,s in enumerate(students,1):
        print("Student",i)
        print("Name:",s["name"])
        print("Roll:",s["roll"])
        print("Email:",s["email"])
        print("Department:",s["dept"])
def search_student(students):
    key=input("Enter search term name email or roll: ").lower()
    found=False
    for s in students:
        if key in s["name"].lower() or key in s["email"].lower() or key==str(s["roll"]):
            print("Student found")
            print("Name:",s["name"])
            print("Roll:",s["roll"])
            print("Email:",s["email"])
            print("Department:",s["dept"])
            found=True
    if not found:
        print("No matching student found")
def remove_student(students):
    try:
        roll=int(input("Enter roll number to delete: "))
        for s in students:
            if s["roll"]==roll:
                confirm=input("Are you sure yes or no: ").lower()
                if confirm=="yes":
                    students.remove(s)
                    save_students(students)
                    print("Student deleted successfully")
                return
        print("Roll number not found")
    except ValueError:
        print("Roll number must be an integer")
def menu():
    students=load_students()
    print("Loading student records complete")
    while True:
        print("Menu")
        print("1 Add student")
        print("2 View students")
        print("3 Search student")
        print("4 Remove student")
        print("5 Exit")
        choice=input("Enter your choice: ")
        if choice=="1": add_student(students)
        elif choice=="2": view_students(students)
        elif choice=="3": search_student(students)
        elif choice=="4": remove_student(students)
        elif choice=="5":
            print("Program closed");break
        else:
            print("Invalid choice")
menu()
