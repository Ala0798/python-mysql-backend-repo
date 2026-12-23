from students import create_student, get_students

# name = input('Introduceti numele studentului: ')
# create_student(name)

students = get_students()

for student in students:
    print(student)