import argparse
import os
from dataBase import *
from cliStyle import *

def main():
    parser = argparse.ArgumentParser(description=("Student Success Tracker CLI."))
    subParsers = parser.add_subparsers(dest="command", help="Available commands")

    # Initialize database
    subParsers.add_parser(
        "init-db",
        help="Create the students table and insert demo students.",
        description=("Initialize the database.\nCreates the students table if it does not exist and inserts demo student records."))


    # Add a student
    addCmd = subParsers.add_parser(
        "add",
        help="Add a new student to the database.",
        description=("Add a new student to the database.\nRequired fields: name, email, major, GPA.\nStatus defaults to 'active'."))
    addCmd.add_argument("--name", required=True, help="Student's full name")
    addCmd.add_argument("--email", required=True, help="Student's email address")
    addCmd.add_argument("--major", required=True, help="Student's major/field of study")
    addCmd.add_argument("--gpa", type=float, required=True, help="Student's GPA (0-4)")
    addCmd.add_argument("--status",default="active",help="Student's status: active, probation, graduated")

    # List students
    listCmd = subParsers.add_parser(
        "list",
        help="List all students or filter by status.",
        description=("List students stored in the database.\nOptionally filter students by status."))
    listCmd.add_argument("--status",help="Filter by status: active, probation, graduated")

    # Find students by major
    findCmd = subParsers.add_parser("find-major",help="List students with a specific major.",description=("Find and list all students who belong to a specific major."))
    findCmd.add_argument("major", help="Major to search for")


    # Update GPA
    updateCmd = subParsers.add_parser("update-gpa",help="Update the GPA of a student by ID.",description=("Update a student's GPA using their student ID.\nThe GPA must be between 0 and 4."))
    updateCmd.add_argument("--id", type=int, required=True, help="Student ID to update")
    updateCmd.add_argument("--gpa", type=float, required=True, help="New GPA (0-4)")

    # Delete student
    deleteCmd = subParsers.add_parser("delete",help="Delete a student by ID.",description=("Delete a student record from the database using the student ID."))
    deleteCmd.add_argument("--id", type=int, required=True, help="Student ID to delete")

    # Clear all students
    subParsers.add_parser("clear", help="Remove all student records from the database table.",description=("Delete ALL student records from the database.\nThis action cannot be undone."))

    # Remove database file
    subParsers.add_parser("remove-db",help="Delete the entire database file.",description=("Completely remove the database file from disk.\nAll data will be permanently lost."))

    args = parser.parse_args()
    createTable()


    try:
        if args.command == "init-db":
            count = defaultStudents()
            if count != 0:
                showMessage(f"{count} demo students inserted.")
                


        elif args.command == "add":
            studentId = addStudent(args.name, args.email, args.major, args.gpa, args.status)
            if studentId != None:
                showMessage(f"Student added with ID {studentId}")


        elif args.command == "list":
            students = getStudents(args.status)
            displayStudents(students)


        elif args.command == "find-major":
            students = findStudentsByMajor(args.major)
            if students != 0:
                displayStudents(students, f"Major: {args.major}")



        elif args.command == "update-gpa":
            row = updateGpa(args.id, args.gpa)
            if row != None :
                showMessage("student updated.")


        elif args.command == "delete":
            row = deleteStudent(args.id)
            if row != None :
                showMessage("student deleted.", "red")

        #just for  test
        elif args.command == "clear":
            with getConnection() as conn:
                cursor = conn.execute("DELETE FROM students")
                showMessage(f"{cursor.rowcount} student(s) deleted from table.", "red")

        elif args.command == "remove-db":
            if os.path.exists(dbName):
                os.remove(dbName)
                showMessage(f"Database file '{dbName}' removed.", "red")
            else: 
                showMessage(f"Database file '{dbName}' does not exist.", "yellow")

        else:
            showMessage(f"This command '{dbName}' does not exist.", "yellow")
            parser.print_help()


    except ValueError as e:
        showMessage(e, "red")

    except Exception as e:
        showMessage(f"ERROR: {e}", "red")

if __name__ == "__main__":
    main()
