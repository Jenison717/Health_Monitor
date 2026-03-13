import sqlite3

conn = sqlite3.connect("patients.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS patients(
name TEXT,
age INTEGER,
bmi REAL,
risk TEXT,
score INTEGER
)
""")

def save_patient(name, age, bmi, risk, score):

    cursor.execute(
        "INSERT INTO patients VALUES (?,?,?,?,?)",
        (name, age, bmi, risk, score)
    )

    conn.commit()