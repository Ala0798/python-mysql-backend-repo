from students import create_student, get_students
from tasks import update_student_name

from students import delete_student

from tasks import create_task

from tasks import get_tasks

student_id = int(input('Introduceti ID-ul studentului: '))
title = input('Introduceti titlul task-ului: ')
status = input('Introduceti status-ul (todo/doing/done): ')

create_task(student_id, title, status)

print('Task creat cu succes!')

student_id = int(input('Introduceti ID-ul studentului pentru stergere: '))

delete_student(student_id)

print('Studentul a fost sters.')

student_id = int(input('Introduceți ID-ul studentului: '))
new_name = input('Introduceți noul nume: ')

update_student_name(student_id, new_name)

print('Studentul a fost actualizat.')

# name = input('Introduceti numele studentului: ')
# create_student(name)

# students = get_students()
#
# for student in students:
#      print(student)

tasks = get_tasks()

for task in tasks:
    print(task)