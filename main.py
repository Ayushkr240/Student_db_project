from fastapi import FastAPI
import mysql.connector

app = FastAPI()

# Database connection function
def get_db_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="ayush@14",
        database="student_db"
    )
    return conn

@app.get("/")
def home():
    return {"message": "API is working with DB 🚀"}

@app.get("/students")
def get_students():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students LIMIT 10")
    students = cursor.fetchall()

    cursor.close()
    conn.close()

    return students

@app.get("/student/{roll_no}")
def get_student_by_roll(roll_no: str):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM students WHERE roll_no = %s"
    cursor.execute(query, (roll_no,))
    
    student = cursor.fetchone()

    cursor.close()
    conn.close()

    if student:
        return student
    else:
        return {"error": "Student not found"}
    

@app.get("/students/filter")
def filter_students(year: int, branch: str):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT * FROM students 
    WHERE year = %s AND branch = %s
    """
    
    cursor.execute(query, (year, branch))
    students = cursor.fetchall()

    cursor.close()
    conn.close()

    return students

from typing import Optional

@app.get("/students/search")
def search_students(year: Optional[int] = None, branch: Optional[str] = None):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM students WHERE 1=1"
    values = []

    if year:
        query += " AND year = %s"
        values.append(year)

    if branch:
        query += " AND branch = %s"
        values.append(branch)

    cursor.execute(query, tuple(values))
    students = cursor.fetchall()

    cursor.close()
    conn.close()

    return students

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)