# app.py
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Harshit@1234",
    database="bank"
)

cursor = conn.cursor()
cursor.execute("SELECT * FROM information")

for row in cursor.fetchall():
    print(row)

cursor.close()
conn.close()
