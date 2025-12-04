from datetime import datetime
from managers.university_manager import UniversityManager
from models.student import Student
from managers.logger import Logger
import sys


# Functie pentru a curata inputul de slash-ul de la inceput daca exista
# Rezolva discrepanta dintre 'nf/...' si '/ns/...' din imagini
def parse_input(input_str):
    clean_str = input_str.strip()
    if clean_str.startswith('/'):
        clean_str = clean_str[1:]
    return clean_str.split('/')


def handle_general_ops(manager):
    while True:
        print("\nGeneral operations")
        print("What do you want to do?\n")
        print("nf/<faculty name>/<faculty abbreviation>/<field> - create faculty")
        print("ss/<student email> - search student and show faculty")
        print("df - display faculties")
        print("df/<field> - display all faculties of a field")
        print("\nb - Back")
        print("q - Quit Program\n")

        raw_input = input("your input> ")
        parts = parse_input(raw_input)

        if not parts or parts[0] == '':
            continue

        cmd = parts[0]

        if cmd == 'nf' and len(parts) == 4:
            manager.create_faculty(parts[1], parts[2], parts[3])

        elif cmd == 'ss' and len(parts) == 2:
            fac = manager.get_student_faculty(parts[1])
            if fac:
                print(f"Student belongs to: {fac.name}")
            else:
                print("Student not found.")

        elif cmd == 'df':
            if len(parts) == 1:
                print("Displaying faculties:")
                for f in manager.faculties:
                    print(f)
            elif len(parts) == 2:
                print(f"Displaying faculties for field {parts[1]}:")
                for f in manager.faculties:
                    if hasattr(f.study_field, 'value') and f.study_field.value == parts[1]:
                        print(f)
                    elif str(f.study_field) == parts[1]:
                        print(f)

        elif cmd == 'q':
            manager.save_state()
            sys.exit()

        elif cmd == 'b':
            break  # Iese din bucla while si revine in main

        else:
            print("Invalid command or format.")


def handle_faculty_ops(manager):
    while True:
        print("\nFaculty operations")
        print("What do you want to do?\n")
        print("ns/<faculty abbreviation>/<first name>/<last name>/<email>/<day>/<month>/<year> - create student")
        print("gs/<email> - (g)raduate (s)tudent")
        print("ds/<faculty abbreviation> - (d)isplay enrolled (s)tudents")
        print("dg/<faculty abbreviation> - (d)isplay (g)raduated students")
        print("bf/<faculty abbreviation>/<email> - check if student (b)elongs to (f)aculty")
        print("\nb - Back")
        print("q - Quit Program\n")

        raw_input = input("your input> ")
        parts = parse_input(raw_input)

        if not parts or parts[0] == '':
            continue

        cmd = parts[0]

        if cmd == 'ns' and len(parts) == 8:
            # Exemplu input: /ns/fcim/Ionel/Gavrev/i.gavrev@isa.utm.md/1/4/2002
            fac = manager.find_faculty(parts[1])
            if fac:
                try:
                    # Formatare data nastere
                    dob = f"{parts[5]}-{parts[6]}-{parts[7]}"
                    # Data inrolarii este data curenta
                    st = Student(parts[2], parts[3], parts[4], datetime.now(), dob)
                    fac.add_student(st)
                    Logger.log(f"Student created: {parts[4]} in {parts[1]}")
                    print("Student enrolled.")
                except Exception as e:
                    print(f"Error creating student: {e}")
            else:
                print(f"Faculty '{parts[1]}' not found.")

        elif cmd == 'gs' and len(parts) == 2:
            found = False
            for f in manager.faculties:
                if f.graduate_student(parts[1]):
                    Logger.log(f"Student graduated: {parts[1]}")
                    print(f"Student {parts[1]} graduated from {f.abbreviation}")
                    found = True
                    break
            if not found:
                print("Student not found.")

        elif cmd == 'ds' and len(parts) == 2:
            fac = manager.find_faculty(parts[1])
            if fac:
                print(f"Enrolled students in {parts[1]}:")
                for s in fac.get_enrolled_students():
                    print(s)
            else:
                print("Faculty not found.")

        elif cmd == 'dg' and len(parts) == 2:
            fac = manager.find_faculty(parts[1])
            if fac:
                print(f"Graduated students in {parts[1]}:")
                for s in fac.get_graduated_students():
                    print(s)
            else:
                print("Faculty not found.")

        elif cmd == 'bf' and len(parts) == 3:
            fac = manager.find_faculty(parts[1])
            if fac and fac.has_student(parts[2]):
                print("Yes")
            else:
                print("No")

        elif cmd == 'q':
            manager.save_state()
            sys.exit()

        elif cmd == 'b':
            break  # Revine in main

        else:
            print("Invalid command or format.")


def main():
    manager = UniversityManager()

    print("Welcome to TUM's student management system!")

    while True:
        print("\nWhat do you want to do?")
        print("g - General operations")
        print("f - Faculty operations")
        print("s - Student operations")
        print("\nq - Quit Program\n")

        choice = input("your input> ").strip().lower()

        if choice == 'g':
            handle_general_ops(manager)
        elif choice == 'f':
            handle_faculty_ops(manager)
        elif choice == 's':
            print("Student operations are currently under Faculty operations (see 'f').")
        elif choice == 'q':
            manager.save_state()
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()