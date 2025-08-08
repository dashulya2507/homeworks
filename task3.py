class Reviewer:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname

    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}'


class Lecturer:
    def __init__(self, name, surname, grades=None):
        self.name = name
        self.surname = surname
        # оценки за лекции - список чисел
        if grades is None:
            self.grades = []
        else:
            self.grades = grades

    def average_grade(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        avg = self.average_grade()
        return f'Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {avg:.1f}'

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            print("Нельзя сравнивать Lecturer с другим классом")
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            print("Нельзя сравнивать Lecturer с другим классом")
            return NotImplemented
        return self.average_grade() > other.average_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            print("Нельзя сравнивать Lecturer с другим классом")
            return NotImplemented
        return self.average_grade() == other.average_grade()


class Student:
    def __init__(self, name, surname, grades=None, courses_in_progress=None, finished_courses=None):
        self.name = name
        self.surname = surname
        if grades is None:
            self.grades = []
        else:
            self.grades = grades
        if courses_in_progress is None:
            self.courses_in_progress = []
        else:
            self.courses_in_progress = courses_in_progress
        if finished_courses is None:
            self.finished_courses = []
        else:
            self.finished_courses = finished_courses

    def average_grade(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        avg = self.average_grade()
        courses_in_progress_str = ', '.join(self.courses_in_progress)
        finished_courses_str = ', '.join(self.finished_courses)
        return f'Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за домашние задания: {avg:.1f}\nКурсы в процессе изучения: {courses_in_progress_str}\nЗавершенные курсы: {finished_courses_str}'

    def __lt__(self, other):
        if not isinstance(other, Student):
            print("Нельзя сравнивать Student с другим классом")
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __gt__(self, other):
        if not isinstance(other, Student):
            print("Нельзя сравнивать Student с другим классом")
            return NotImplemented
        return self.average_grade() > other.average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            print("Нельзя сравнивать Student с другим классом")
            return NotImplemented
        return self.average_grade() == other.average_grade()


# Пример использования

rev = Reviewer("Some", "Buddy")
print(rev)
print()

lect1 = Lecturer("Some", "Buddy", [9, 10, 10])
lect2 = Lecturer("John", "Smith", [8, 9, 9])
print(lect1)
print(lect2)
print("lect1 > lect2?", lect1 > lect2)
print()

stud1 = Student("Ruoy", "Eman", [10, 9, 10], ["Python", "Git"], ["Введение в программирование"])
stud2 = Student("Anna", "Ivanova", [8, 8, 9], ["Python"], ["Введение в программирование", "Git"])
print(stud1)
print(stud2)
print("stud1 == stud2?", stud1 == stud2)