import json
import os

RESET  = "\033[0m"
CYAN   = "\033[36m"
GREEN  = "\033[32m"
YELLOW = "\033[33m"
RED    = "\033[31m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")


DATA_FILE = os.path.join(os.path.dirname(__file__), "gradebook.json")


def load_data():
    if not os.path.exists(DATA_FILE):
        return {"courses": []}
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except:
        return {"courses": []}


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


# -------------------------
# ADD COURSE
# -------------------------
def add_course(data):
    clear()
    print(CYAN + "=== ADD COURSE ===" + RESET)

    code = input("Enter course code: ").strip().upper()
    for c in data["courses"]:
        if c["code"] == code:
            print(RED + "Course already exists." + RESET)
            return

    name = input("Enter course name: ").strip()
    if not name:
        print(RED + "Course name cannot be empty." + RESET)
        return

    credits_raw = input("Enter course credits: ").strip()
    try:
        credits = int(credits_raw)
        if credits <= 0:
            print(RED + "Credits must be positive." + RESET)
            return
    except:
        print(RED + "Credits must be an integer." + RESET)
        return

    semester = input("Enter semester (e.g., Fall 2023): ").strip()
    if not semester:
        print(RED + "Semester cannot be empty." + RESET)
        return

    score_raw = input("Enter course score (0-100): ").strip()
    try:
        score = float(score_raw)
        if not (0 <= score <= 100):
            print(RED + "Score must be between 0–100." + RESET)
            return
    except:
        print(RED + "Score must be a number." + RESET)
        return

    dict_course = {
        "code": code,
        "name": name,
        "credits": int(credits),
        "semester": semester,
        "score": float(score)
    }

    data["courses"].append(dict_course)
    save_data(data)
    print(GREEN + "Course added successfully." + RESET)


# -------------------------
# UPDATE COURSE
# -------------------------
def update_course(data):
    clear()
    print(CYAN + "=== UPDATE COURSE ===" + RESET)

    code = input("Enter course code to update: ").strip().upper()

    found = None
    for c in data["courses"]:
        if c["code"] == code:
            found = c
            break

    if found is None:
        print(RED + "Course not found." + RESET)
        return

    print(YELLOW + "Leave empty to keep current value." + RESET)

    new_name = input(f"Name [{found['name']}]: ").strip()
    if new_name:
        found["name"] = new_name

    new_credits = input(f"Credits [{found['credits']}]: ").strip()
    if new_credits:
        try:
            new_credits = int(new_credits)
            if new_credits > 0:
                found['credits'] = new_credits
        except:
            print(RED + "Invalid credits. Skipped." + RESET)

    new_sem = input(f"Semester [{found['semester']}]: ").strip()
    if new_sem:
        found["semester"] = new_sem

    new_score = input(f"Score [{found['score']}]: ").strip()
    if new_score:
        try:
            new_score = float(new_score)
            if 0 <= new_score <= 100:
                found["score"] = new_score
        except:
            print(RED + "Invalid score. Skipped." + RESET)

    save_data(data)
    print(GREEN + "Course updated successfully." + RESET)


# -------------------------
# DELETE COURSE
# -------------------------
def delete_course(data):
    clear()
    print(CYAN + "=== DELETE COURSE ===" + RESET)

    code = input("Enter course code to delete: ").strip().upper()

    for i, c in enumerate(data["courses"]):
        if c["code"] == code:
            del data["courses"][i]
            save_data(data)
            print(GREEN + "Course deleted." + RESET)
            return

    print(RED + "Course not found." + RESET)


# -------------------------
# VIEW GRADEBOOK
# -------------------------
def view_gradebook(data):
    clear()
    print(CYAN + "=== GRADEBOOK ===" + RESET)

    if not data["courses"]:
        print(YELLOW + "No available courses." + RESET)
        return

    print(f"{'CODE':<10} {'NAME':<30} {'CR':<5} {'SEMESTER':<15} {'SCORE':<5}")
    print("-" * 70)

    for c in data["courses"]:
        print(f"{c['code']:<10} {c['name']:<30} {c['credits']:<5} {c['semester']:<15} {c['score']:<5}")


# -------------------------
# GPA OVERALL
# -------------------------
def calculate_gpa(data):
    clear()

    if not data["courses"]:
        print(YELLOW + "No courses to calculate GPA." + RESET)
        return

    total_points = 0
    total_credits = 0

    for c in data["courses"]:
        score = float(c["score"])
        credit = int(c["credits"])
        total_points += score * credit
        total_credits += credit

    gpa = total_points / total_credits
    print(GREEN + f"Overall GPA: {gpa:.2f}" + RESET)


# -------------------------
# GPA BY SEMESTER
# -------------------------
def gpa_by_semester(data):
    clear()
    sem = input("Enter semester: ").strip().lower()

    total_points = 0
    total_credits = 0
    found = False

    for c in data["courses"]:
        if c["semester"].lower() == sem:
            found = True
            score = float(c["score"])
            credit = int(c["credits"])
            total_points += score * credit
            total_credits += credit

    if not found:
        print(YELLOW + "No courses found for this semester." + RESET)
        return

    gpa = total_points / total_credits
    print(GREEN + f"GPA for {sem}: {gpa:.2f}" + RESET)


# -------------------------
# MAIN MENU
# -------------------------
def main():
    data = load_data()

    while True:
        clear()
        print(CYAN + "┌" + "─" * 33 + "┐" + RESET)
        print(CYAN + "│      STUDENT GRADEBOOK CLI      │" + RESET)
        print(CYAN + "└" + "─" * 33 + "┘" + RESET)

        print(" 1. Add Course")
        print(" 2. Update Course")
        print(" 3. Delete Course")
        print(" 4. View Gradebook")
        print(" 5. GPA Overall")
        print(" 6. GPA By Semester")
        print(" 7. Exit\n")

        choice = input("Select an option (1-7): ").strip()

        if choice == "1":
            add_course(data); input("\nPress Enter to continue...")
        elif choice == "2":
            update_course(data); input("\nPress Enter to continue...")
        elif choice == "3":
            delete_course(data); input("\nPress Enter to continue...")
        elif choice == "4":
            view_gradebook(data); input("\nPress Enter to continue...")
        elif choice == "5":
            calculate_gpa(data); input("\nPress Enter to continue...")
        elif choice == "6":
            gpa_by_semester(data); input("\nPress Enter to continue...")
        elif choice == "7":
            print(GREEN + "Exiting program..." + RESET)
            break
        else:
            print(RED + "Invalid choice." + RESET)
            input("Press Enter to continue...")


if __name__ == "__main__":
    main()
