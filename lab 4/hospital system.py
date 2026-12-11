
patients = {}


PRIORITY_LABELS = {1: "Critical", 2: "Serious", 3: "Stable", 4: "Minor"}



def register_patient(pid, name, age, department, diagnosis, priority):
    if pid in patients:                                    
        return f"Error: Patient ID {pid} already registered"
    if not (1 <= priority <= 4):
        return "Error: Priority must be 1 (Critical) to 4 (Minor)"
    if age < 0 or age > 150:
        return "Error: Invalid age"
    patients[pid] = {
        "name": name,
        "age": age,
        "department": department,
        "diagnosis": diagnosis,
        "priority": priority,
        "status": "waiting"                               
    }
    return f"Patient '{name}' ({pid}) registered — priority {PRIORITY_LABELS[priority]}"



def search_patient(pid):
    if pid not in patients:
        print(f"No patient with ID {pid}")
        return None
    return patients[pid]


def show_patient(pid):
    p = search_patient(pid)
    if p is None:
        return
    print(f"\nPatient ID:  {pid}")
    print(f"Name:        {p['name']}")
    print(f"Age:         {p['age']}")
    print(f"Department:  {p['department']}")
    print(f"Diagnosis:   {p['diagnosis']}")
    print(f"Priority:    {p['priority']} ({PRIORITY_LABELS[p['priority']]})")
    print(f"Status:      {p['status']}")



def update_patient(pid, field, value):
    if pid not in patients:
        return f"Error: No patient with ID {pid}"
    valid_fields = {"name", "age", "department", "diagnosis", "priority", "status"}
    if field not in valid_fields:
        return f"Error: Invalid field '{field}'. Choose from {valid_fields}"


    if field == "age":
        if not (0 <= value <= 150):
            return "Error: Invalid age"
        value = int(value)
    elif field == "priority":
        if not (1 <= value <= 4):
            return "Error: Priority must be 1–4"
        value = int(value)
    elif field == "status":
        if value not in {"waiting", "in-treatment", "discharged"}:
            return "Error: Status must be waiting / in-treatment / discharged"

    patients[pid][field] = value
    return f"Updated {field} for patient {pid}"



def remove_patient(pid):
    if pid not in patients:
        return f"Error: No patient with ID {pid}"
    removed = patients.pop(pid)
    return f"Removed patient '{removed['name']}' ({pid})"



def display_patients():
    if not patients:
        print("No patients registered.")
        return
    print(f"\n{'ID':<8} {'Name':<18} {'Age':>4} {'Department':<15} "
          f"{'Priority':<12} {'Status'}")
    print("-" * 80)
    for pid, p in sorted(patients.items(),
                         key=lambda x: (x[1]["priority"], x[0])):
        pr_label = f"{p['priority']} ({PRIORITY_LABELS[p['priority']]})"
        print(f"{pid:<8} {p['name']:<18} {p['age']:>4} "
              f"{p['department']:<15} {pr_label:<12} {p['status']}")



def patients_by_priority(priority=None):
    """Return patients sorted by priority (ascending = most urgent first).
    If a specific priority is given, return only those patients.
    """
    if priority is None:
        rows = list(patients.items())
    else:
        rows = [(pid, p) for pid, p in patients.items()
                if p["priority"] == priority]
    return sorted(rows, key=lambda x: x[1]["priority"])


def display_by_priority(priority=None):
    rows = patients_by_priority(priority)
    if not rows:
        label = PRIORITY_LABELS.get(priority, "any")
        print(f"No patients with priority {label}.")
        return
    title = (f"Patients with priority {priority} "
             f"({PRIORITY_LABELS[priority]})" if priority
             else "All patients by priority")
    print(f"\n{title}:")
    print(f"{'ID':<8} {'Name':<18} {'Priority':<12} {'Department':<15} {'Status'}")
    print("-" * 70)
    for pid, p in rows:
        pr_label = f"{p['priority']} ({PRIORITY_LABELS[p['priority']]})"
        print(f"{pid:<8} {p['name']:<18} {pr_label:<12} "
              f"{p['department']:<15} {p['status']}")



def waiting_patients():
    """Patients with status 'waiting', sorted by priority then ID."""
    waiting = [(pid, p) for pid, p in patients.items()
               if p["status"] == "waiting"]
    return sorted(waiting, key=lambda x: (x[1]["priority"], x[0]))


def display_waiting():
    rows = waiting_patients()
    if not rows:
        print("No patients currently waiting for treatment.")
        return
    print(f"\nPatients waiting for treatment ({len(rows)}):")
    print(f"{'ID':<8} {'Name':<18} {'Priority':<12} {'Department':<15} {'Diagnosis'}")
    print("-" * 80)
    for pid, p in rows:
        pr_label = f"{p['priority']} ({PRIORITY_LABELS[p['priority']]})"
        print(f"{pid:<8} {p['name']:<18} {pr_label:<12} "
              f"{p['department']:<15} {p['diagnosis']}")



def menu():
    register_patient("P001", "Alice", 34, "Cardiology",
                     "Hypertension", 3)
    register_patient("P002", "Bob", 67, "Emergency",
                     "Chest pain", 1)
    register_patient("P003", "Carol", 45, "Orthopaedics",
                     "Fractured arm", 2)
    register_patient("P004", "David", 23, "General",
                     "Flu", 4)

    while True:
        print("\n=== Hospital Patient Management ===")
        print("1. Register patient    2. Search patient")
        print("3. Update patient      4. Remove patient")
        print("5. Display patients    6. By priority")
        print("7. Waiting patients    0. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            pid = input("Patient ID: ").strip()
            name = input("Name: ").strip()
            age = int(input("Age: "))
            dept = input("Department: ").strip()
            diag = input("Diagnosis: ").strip()
            pr = int(input("Priority (1=Critical, 2=Serious, 3=Stable, 4=Minor): "))
            print(register_patient(pid, name, age, dept, diag, pr))

        elif choice == "2":
            show_patient(input("Patient ID: ").strip())

        elif choice == "3":
            pid = input("Patient ID: ").strip()
            field = input("Field (name/age/department/diagnosis/priority/status): ").strip().lower()
            raw = input(f"New {field}: ").strip()
            # Convert numeric fields
            if field in {"age", "priority"}:
                value = int(raw)
            else:
                value = raw
            print(update_patient(pid, field, value))

        elif choice == "4":
            print(remove_patient(input("Patient ID: ").strip()))

        elif choice == "5":
            display_patients()

        elif choice == "6":
            raw = input("Priority (1-4) or blank for all: ").strip()
            display_by_priority(int(raw) if raw else None)

        elif choice == "7":
            display_waiting()

        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()