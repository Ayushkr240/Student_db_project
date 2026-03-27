import mysql.connector
from faker import Faker
import random

fake = Faker()

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="ayush@14",
    database="student_db"
)

cursor = conn.cursor()

branches = [
    "CSE-1", "CSE-2",
    "IT-1", "IT-2",
    "CE-1", "CE-2",
    "ENTC-1", "ENTC-2",
    "R&A-1", "R&A-2",
    "MECH"
]

clubs_list = [
    "Coding Club", "Robotics Club", "Drama Club",
    "Music Club", "Sports Club", "AI Club"
]

positions = ["Member", "Coordinator", "Lead", "Head"]

roll_counter = 1001

for branch in branches:
    for i in range(20):
        roll_no = f"{branch}-{roll_counter}"
        name = fake.name()
        dob = fake.date_of_birth(minimum_age=18, maximum_age=24)
        address = fake.address()
        blood_group = random.choice(["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"])
        cgpa = round(random.uniform(6.0, 9.8), 2)
        year = random.randint(1, 4)
        clubs = ", ".join(random.sample(clubs_list, random.randint(1, 2)))
        position = random.choice(positions)
        attendance = f"{random.randint(65, 95)}%"

        query = """
        INSERT INTO students 
        (roll_no, name, dob, address, blood_group, cgpa, year, branch, clubs, position, attendance)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            roll_no, name, dob, address, blood_group,
            cgpa, year, branch, clubs, position, attendance
        )

        cursor.execute(query, values)
        roll_counter += 1

conn.commit()
cursor.close()
conn.close()

print("✅ 220 Student Records Inserted Successfully!")