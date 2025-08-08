class Reviewer:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname

    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}'


class Lecturer:
    def __init__(self, name, surname, courses=None, grades=None):
        self.name = name
        self.surname = surname
        # список курсов, которые ведет лектор
        self.courses = courses or []
        # оценки за лекции по курсам в виде словаря: {курс: [оценки]}
        self.grades = grades or {}

    def average_grade(self):
        all_grades = []
        for grade_list in self.grades.values():
            all_grades.extend(grade_list)
        if len(all_grades) == 0:
            return 0
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg = self.average_grade()
        return f'Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {avg:.1f}'

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() > other.average_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() == other.average_grade()


class Student:
    def __init__(self, name, surname, courses_in_progress=None, finished_courses=None, grades=None):
        self.name = name
        self.surname = surname
        # курсы, которые студент сейчас учит
        self.courses_in_progress = courses_in_progress or []
        # завершённые курсы
        self.finished_courses = finished_courses or []
        # оценки по курсам в виде словаря: {курс: [оценки]}
        self.grades = grades or {}

    def average_grade(self):
        all_grades = []
        for grade_list in self.grades.values():
            all_grades.extend(grade_list)
        if len(all_grades) == 0:
            return 0
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg = self.average_grade()
        courses_in_progress_str = ', '.join(self.courses_in_progress)
        finished_courses_str = ', '.join(self.finished_courses)
        return (f'Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за домашние задания: {avg:.1f}\n'
                f'Курсы в процессе изучения: {courses_in_progress_str}\nЗавершенные курсы: {finished_courses_str}')

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() > other.average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() == other.average_grade()


def average_student_grade_on_course(students, course_name):
    total = 0
    count = 0
    for student in students:
        if course_name in student.grades:
            grades = student.grades[course_name]
            total += sum(grades)
            count += len(grades)
    if count == 0:
        return 0
    return total / count


def average_lecturer_grade_on_course(lecturers, course_name):
    total = 0
    count = 0
    for lecturer in lecturers:
        if course_name in lecturer.grades:
            grades = lecturer.grades[course_name]
            total += sum(grades)
            count += len(grades)
    if count == 0:
        return 0
    return total / count


# Создаем 2 экземпляра каждого класса

rev1 = Reviewer("Ivan", "Ivanov")
rev2 = Reviewer("Petr", "Petrov")

lect1 = Lecturer("Anna", "Smirnova", ["Python", "Git"], {"Python": [9, 8, 10], "Git": [8, 9]})
lect2 = Lecturer("Oleg", "Sidorov", ["Python", "C++"], {"Python": [7, 7, 8], "C++": [9, 10]})
stud1 = Student("Maria", "Kuznetsova", ["Python", "Git"], ["Математика"], {"Python": [10, 9, 10], "Git": [9, 8]})
stud2 = Student("Alexey", "Smirnov", ["Python", "C++"], ["Физика"], {"Python": [8, 7], "C++": [10, 9]})

# Выводим объекты (вызываем __str__)

print(rev1)
print()
print(rev2)
print()

print(lect1)
print()
print(lect2)
print()

print(stud1)
print()
print(stud2)
print()

# Сравнения лекторов и студентов

print("lect1 > lect2?", lect1 > lect2)
print("stud1 == stud2?", stud1 == stud2)
print()

# Используем функции подсчёта средней оценки за курс

course = "Python"
print(f"Средняя оценка студентов по курсу {course}: {average_student_grade_on_course([stud1, stud2], course):.1f}")
print(f"Средняя оценка лекторов по курсу {course}: {average_lecturer_grade_on_course([lect1, lect2], course):.1f}")

course = "Git"
print(f"Средняя оценка студентов по курсу {course}: {average_student_grade_on_course([stud1, stud2], course):.1f}")
print(f"Средняя оценка лекторов по курсу {course}: {average_lecturer_grade_on_course([lect1, lect2], course):.1f}")

course = "C++"
print(f"Средняя оценка студентов по курсу {course}: {average_student_grade_on_course([stud1, stud2], course):.1f}")
print(f"Средняя оценка лекторов по курсу {course}: {average_lecturer_grade_on_course([lect1, lect2], course):.1f}")