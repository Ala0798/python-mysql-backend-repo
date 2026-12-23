from db import cursor, connection

def create_student(name):
    query = "INSERT INTO students (name) VALUES (%s)"
    cursor.execute(query, (name,))
    connection.commit()

def get_students():
    cursor.execute("SELECT * FROM students")
    return cursor.fetchall()

def delete_student(student_id):
    query = 'DELETE FROM students WHERE id = %s'
    cursor.execute(query, (student_id,))
    connection.commit()