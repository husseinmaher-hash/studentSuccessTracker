import re
import sqlite3
from datetime import datetime ,timezone
from exceptions import *
from cliStyle import showMessage

dbName = "success_tracker.db"


def getCurrentTime():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")

def getConnection():
    conn = sqlite3.connect(dbName)
    conn.row_factory = sqlite3.Row
    return conn




def createTable():
    with getConnection() as conn:
        conn.execute("""
                        create table if not exists students (
                            id integer primary key autoincrement,
                            name text not null,
                            email text unique not null,
                            major text not null,
                            gpa real check (gpa between 0 and 4),
                            status text check (status in ('active','probation','graduated')) default 'active',
                            last_updated text default (getCurrentTime()));""")


# Validation
def validateGpa(gpa):
    if not (0 <= gpa <= 4):
        raise invalidateGpa("GPA must be between 0 and 4")


def validateStatus(status):
    validStatuses = ("active", "probation", "graduated")
    if status not in validStatuses:
        raise invalidateStatus(f"Status must be one of {validStatuses}")
    


def validateStudentId(studentId):
    # check if id is int
    if not isinstance(studentId, int) or studentId <= 0:
        raise invalidateStudentIdNotIntNumber(f"Student id must be a positive integer. Dont like : {studentId}")

    # Check if id in the database
    with getConnection() as conn:
        cursor = conn.execute("select id from students where id = ?", (studentId,))
        result = cursor.fetchone()
        if not result:
            raise invalidateStudentIdNotFound(f"Student ID {studentId} does not exist.")

    return True



def validateEmail(email):
    if not isinstance(email, str):
        raise notStringEmail("Email must be a string")

    email = email.strip()

    pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    if not re.match(pattern, email):
        raise invalidEmail(f"Invalid email format: {email}")

    return True




# add default Students to tables
def defaultStudents():
    dStudents = [
        ("Jussein maher", "jussein@gmail.com", "CS", 4, "active"),
        ("hussein maher", "hussein@gmail.com", "CS", 4, "graduated"),
        ("sara ali", "sara@gmail.com", "CIS", 3.4, "probation"),
    ]

    stuCount = 0
    with getConnection() as conn:
        cursor = conn.cursor()
        for student in dStudents:
            try:
                cursor.execute("""
                    insert into students
                    (name, email, major, gpa, status, last_updated)
                    values (?, ?, ?, ?, ?, ?)""", (*student, getCurrentTime()))
                
                stuCount+=1
            except sqlite3.IntegrityError as e:
                showMessage(f"Integrity Error: {e} the row already exists", "red")
            
            except Exception as e:
                showMessage(f"Unknown error occurred : {e}")

    return stuCount



# Query to data 
def addStudent(name, email, major, gpa, status):
    try:
        validateGpa(gpa)
        validateStatus(status)
        validateEmail(email)

        with getConnection() as conn:
            cursor = conn.execute("""
                insert into students
                (name, email, major, gpa, status, last_updated)
                values (?, ?, ?, ?, ?, ?)""", (name, email, major, gpa, status,getCurrentTime()))
            
            return cursor.lastrowid
        
    except (invalidEmail ,notStringEmail) as e:
        showMessage(f"ERROR: Invalid Email {e}", "red")

    except invalidateGpa as e:
        showMessage(f"ERROR: Invalid GPA {e}", "red")

    except invalidateStatus as e:
        showMessage(f"ERROR: Invalid Status {e}", "red")
    


    except Exception as e:
        showMessage(f"ERROR: Unknown error occurred {e}", "red")


def getStudents(status=None):
    with getConnection() as conn:
        cursor = conn.cursor()

        if status:
            try:
                validateStatus(status)
            except invalidateStatus as e:
                showMessage(f"ERROR: Cannot enter, Invalid status: {e}", "red")

            cursor.execute("select * from students where status = ? order by gpa desc",(status,))
        
        else:
            cursor.execute("select * from students order by gpa desc")

        return cursor.fetchall()



def findStudentsByMajor(major):
    with getConnection() as conn:
        students = conn.execute("select * from students where major = ?", (major,)).fetchall()
        if len(students) == 0:
            showMessage(f"No students found for major: {major}", "red")
            return 0

        return students


def updateGpa(studentId, gpa):
    try :
        validateGpa(gpa)
        validateStudentId(studentId)
        with getConnection() as conn:
            cursor = conn.execute("update students set gpa = ?, last_updated = ? where id = ?",(gpa,getCurrentTime(), studentId))
            
            return cursor.rowcount
        
    except (invalidateStudentIdNotIntNumber, invalidateStudentIdNotFound) as e:
        showMessage(f"ERROR: ID Issue {e}", "red")

    except invalidateGpa as e:
        showMessage(f"ERROR: GPU Issue  {e}", "red")
    
    except Exception as e:
        showMessage(f"ERROR: {e}", "red")




def deleteStudent(studentId):
    try :
        validateStudentId(studentId)
        with getConnection() as conn:
            cursor = conn.execute("delete from students where id = ?",(studentId,))
            return cursor.rowcount
        
    except (invalidateStudentIdNotIntNumber, invalidateStudentIdNotFound) as e:
        showMessage(f"ERROR: Deletion ID Error: {e}", "red")

    except Exception as e:
        showMessage(f"ERROR: Deletion failed: {e}", "red")


