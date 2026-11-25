choice = 0
marks = []
student = {}
while choice != 8:
    print(
        "1. Add Student\n2. Display Students\n3. Calculate Average\n4. Find Topper\n5. Search Student\n6. Update Marks\n7. Delete Student\n8. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        stu_name = input("Enter your name: ")
        while len(marks) < 3:
            mark = int(input("Enter your marks: "))
            marks.append(mark)
            student[stu_name] = marks

    elif choice == 2:
        if not student:
            print("No student found")
        else:
            for i in student.keys():
                print(f"{i}: {student[i]}")

    elif choice == 3:
        student_name = input("Enter your name: ")
        if student_name in student.keys():
            print(f"Average of {student_name} is {sum(student[student_name])/len(student[student_name])}")
        else:
            print("Student not found")

    elif choice == 4:
        highest = 0
        topper = ""
        for i in student.keys():
            if student[i] > highest:
                highest = student[i]
                topper = i
        print(f"{topper}'s highest mark is {highest}")

    elif choice == 5:
        pass
    elif choice == 6:
        student_name = input("Enter your name: ")
        if student_name in student.keys():
            update_marks = int(input("Enter your marks: "))
            student[student_name] = update_marks
            print(f"{student_name}'s marks is {student[student_name]} ")
        else:
            print("Student not found")

    elif choice == 7:
        student_name = input("Enter your name: ")
        if student_name in student.keys():
            student.pop(student_name)
        else:
            print("Student not found")

    elif choice == 8:
        exit()