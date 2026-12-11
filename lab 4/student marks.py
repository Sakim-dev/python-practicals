
students = {
    "CS001": {
        "name": "John",
        "marks": {
            "Programming": 75,
            "Database": 68,
            "Algorithm": 82
        }
    
}   

}

def add_student(reg, name):
    if reg in students:                         
        return "Error: Registration number already exists"
    students[reg] = {"name": name, "marks": {}}  
    return f"Student {name} ({reg}) added"



def add_marks(reg, course_marks):
    if reg not in students:
        return "Error: Student not found"
    for course, mark in course_marks.items():   
        students[reg]["marks"][course] = mark   
    return "Marks recorded"



def display_all():
    if not students:
        print("No students registered.")
        return
    print(f"\n{'Reg No':<8} {'Name':<15} {'Courses & Marks'}")
    print("-" * 60)
    for reg, info in students.items():
        marks_str = ", ".join(f"{c}: {m}" for c, m in info["marks"].items())
        print(f"{reg:<8} {info['name']:<15} {marks_str}")


def search(reg):
    if reg in students:
        info = students[reg]
        print(f"\nFound: {info['name']} ({reg})")
        for c, m in info["marks"].items():
            print(f"  {c}: {m}")
    else:
        print("Student not found")



def average(reg):
    marks = students[reg]["marks"]
    if not marks:                    
        return 0
    return sum(marks.values()) / len(marks)



def result(reg, pass_mark=40):
    avg = average(reg)
    status = "PASS" if avg >= pass_mark else "FAIL"
    print(f"{students[reg]['name']}: average {avg:.1f} -> {status}")



def top_student():
    if not students:
        print("No students.")
        return
    best_reg, best_avg = None, -1
    for reg in students:
        avg = average(reg)
        if avg > best_avg:
            best_reg, best_avg = reg, avg
    print(f"Top student: {students[best_reg]['name']} "
          f"({best_reg}) with average {best_avg:.1f}")



def above(threshold):
    found = [(reg, students[reg]["name"]) for reg in students
             if average(reg) > threshold]
    if not found:
        print(f"No students above {threshold}.")
        return
    for reg, name in found:
        print(f"{reg} - {name} (avg {average(reg):.1f})")



def menu():
    while True:
        print("\n=== Student Marks Management ===")
        print("1. Add student      2. Add marks")
        print("3. Display all      4. Search")
        print("5. Average          6. Pass/Fail")
        print("7. Top student      8. Above threshold")
        print("0. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            reg = input("Reg no: ").strip()
            name = input("Name: ").strip()
            print(add_student(reg, name))

        elif choice == "2":
            reg = input("Reg no: ").strip()
            cm = {}
            n = int(input("How many courses? "))
            for _ in range(n):
                c = input("  Course: ").strip()
                m = float(input("  Mark: "))
                cm[c] = m
            print(add_marks(reg, cm))

        elif choice == "3":
            display_all()

        elif choice == "4":
            search(input("Reg no to search: ").strip())

        elif choice == "5":
            reg = input("Reg no: ").strip()
            if reg in students:
                print(f"Average: {average(reg):.1f}")
            else:
                print("Student not found")

        elif choice == "6":
            reg = input("Reg no: ").strip()
            if reg in students:
                result(reg)
            else:
                print("Student not found")

        elif choice == "7":
            top_student()

        elif choice == "8":
            t = float(input("Threshold: "))
            above(t)

        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()