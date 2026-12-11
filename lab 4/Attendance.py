attendance = {
 "CS001": {
 "2026-10-01": True,
 "2026-10-03": False,
 "2026-10-05": True
 }
}


# Optional: set of all lecture dates (for computing total lectures held)
lecture_dates = set()


# ---------- Record attendance for one lecture (many students at once) ----------
def record_lecture(date, present_regs, absent_regs):
    """Record attendance for a single lecture.
    present_regs: iterable of students who attended
    absent_regs:  iterable of students who missed
    """
    if date in lecture_dates:
        return f"Error: Attendance for {date} already recorded"
    lecture_dates.add(date)                      # register the lecture date

    for reg in present_regs:
        attendance.setdefault(reg, {})[date] = True
    for reg in absent_regs:
        attendance.setdefault(reg, {})[date] = False

    return f"Recorded attendance for {date}: {len(present_regs)} present, {len(absent_regs)} absent"


# ---------- 1. How many times has a student attended? ----------
def times_attended(reg):
    if reg not in attendance:
        return 0
    return sum(attendance[reg].values())         # True=1, False=0


# ---------- 2. Attendance percentage ----------
def attendance_percentage(reg):
    if reg not in attendance:
        return 0.0
    records = attendance[reg]
    total = len(records)                         # lectures with a recorded status
    if total == 0:
        return 0.0
    present = sum(records.values())
    return (present / total) * 100


# ---------- 3. Students below 75% ----------
def below_threshold(threshold=75.0):
    result = []
    for reg in attendance:
        pct = attendance_percentage(reg)
        if pct < threshold:
            result.append((reg, pct))
    return result


# ---------- 4. Who attended a particular lecture? ----------
def attended_on(date):
    return {reg for reg, recs in attendance.items()
            if recs.get(date) is True}


# ---------- 5. Who missed a particular lecture? ----------
def missed_on(date):
    return {reg for reg, recs in attendance.items()
            if recs.get(date) is False}


# ============================================================
# MENU DRIVER
# ============================================================
def menu():
    # Seed with the handout's example so the demo works immediately
    record_lecture("2026-10-01",
                   present_regs=["CS001", "CS002"],
                   absent_regs=["CS003"])
    record_lecture("2026-10-03",
                   present_regs=["CS002", "CS003"],
                   absent_regs=["CS001"])
    record_lecture("2026-10-05",
                   present_regs=["CS001", "CS002"],
                   absent_regs=["CS003"])

    while True:
        print("\n=== Student Attendance System ===")
        print("1. Record lecture attendance")
        print("2. Times a student attended")
        print("3. Attendance percentage")
        print("4. Students below 75%")
        print("5. Who attended a lecture?")
        print("6. Who missed a lecture?")
        print("7. Show all attendance records")
        print("0. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            date = input("Date (YYYY-MM-DD): ").strip()
            present = input("Present reg nos (comma-separated): ").strip()
            absent = input("Absent reg nos (comma-separated): ").strip()
            pres_list = [r.strip() for r in present.split(",") if r.strip()]
            abs_list = [r.strip() for r in absent.split(",") if r.strip()]
            print(record_lecture(date, pres_list, abs_list))

        elif choice == "2":
            reg = input("Reg no: ").strip()
            print(f"{reg} attended {times_attended(reg)} time(s)")

        elif choice == "3":
            reg = input("Reg no: ").strip()
            print(f"{reg} attendance: {attendance_percentage(reg):.1f}%")

        elif choice == "4":
            rows = below_threshold()
            if not rows:
                print("All students have attendance >= 75%.")
            else:
                print("\nStudents below 75%:")
                for reg, pct in sorted(rows, key=lambda x: x[1]):
                    print(f"  {reg}: {pct:.1f}%")

        elif choice == "5":
            date = input("Date (YYYY-MM-DD): ").strip()
            result = attended_on(date)
            if result:
                print(f"Present on {date}: {', '.join(sorted(result))}")
            else:
                print(f"No attendance recorded for {date} (present list)")

        elif choice == "6":
            date = input("Date (YYYY-MM-DD): ").strip()
            result = missed_on(date)
            if result:
                print(f"Absent on {date}: {', '.join(sorted(result))}")
            else:
                print(f"No attendance recorded for {date} (absent list)")

        elif choice == "7":
            print("\nAll attendance records:")
            print(f"{'Reg':<8} {'Records'}")
            print("-" * 60)
            for reg in sorted(attendance):
                recs = ", ".join(f"{d}:{'P' if v else 'A'}"
                                 for d, v in sorted(attendance[reg].items()))
                print(f"{reg:<8} {recs}")

        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()