from db import cursor, connection


def update_student_name(student_id, new_name):
    query = 'UPDATE students SET name = %s WHERE id = %s'
    cursor.execute(query, (new_name, student_id))
    connection.commit()

from db import cursor, connection


def create_task(student_id, title, status):
    query = 'INSERT INTO tasks (student_id, title, status) VALUES (%s, %s, %s)'
    cursor.execute(query, (student_id, title, status))
    connection.commit()

def get_tasks():
    cursor.execute('SELECT * FROM tasks')
    return cursor.fetchall()

def update_task(task_id, title, status):
    query = 'UPDATE tasks SET title = %s, status = %s WHERE id = %s'
    cursor.execute(query, (title, status, task_id))
    connection.commit()

def delete_task(task_id):
    query = 'DELETE FROM tasks WHERE id = %s'
    cursor.execute(query, (task_id,))
    connection.commit()