class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.courses_in_progress = []  # список курсов, которые студент проходит

    def rate_lecture(self, lecturer, course, grade):
        # Проверяем, что lecturer - это объект класса Lecturer
        if not isinstance(lecturer, Lecturer):
            return 'Ошибка: Оценивать можно только лекторов'
        # Проверяем, что курс, который лектор ведет, есть у студента
        if course not in self.courses_in_progress:
            return 'Ошибка: Студент не записан на этот курс'
        # Проверяем, что лектор прикреплен к этому курсу
        if course not in lecturer.courses_attached:
            return 'Ошибка: Лектор не ведет этот курс'
        # Проверяем, что оценка в 10-балльной шкале
        if not (0 <= grade <= 10):
            return 'Ошибка: Оценка должна быть от 0 до 10'
        # Добавляем оценку в словарь лектора
        if course in lecturer.grades:
            lecturer.grades[course].append(grade)
        else:
            lecturer.grades[course] = [grade]
        # Метод ничего не возвращает при успешной оценке
        return None


class Lecturer:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []  # курсы, которые он ведет
        self.grades = {}  # оценки, которые ставят студенты {курс: [оценки]}


class Reviewer:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def rate_hw(self, student, course, grade):
        # Предположим, что этот метод уже реализован,
        # и ставит оценки студенту за домашки
        pass


# Пример использования из задания

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')

student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

print(student.rate_lecture(lecturer, 'Python', 7))  # None
print(student.rate_lecture(lecturer, 'Java', 8))    # Ошибка: Студент не записан на этот курс
print(student.rate_lecture(lecturer, 'С++', 8))     # Ошибка: Лектор не ведет этот курс
print(student.rate_lecture(reviewer, 'Python', 6))  # Ошибка: Оценивать можно только лекторов

print(lecturer.grades)  # {'Python': [7]}