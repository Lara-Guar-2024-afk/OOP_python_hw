class Student:
    instances = []

    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
        self.__class__.instances.append(self)

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer,
                      Lecturer) and course in lecturer.courses_attached and course in self.courses_in_progress and grade in [
            0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):

        grades = []
        if self.grades:
            for values in self.grades.values():
                grades += [sum(values) / len(values)]
            avg = sum(grades) / len(grades)

        else:
            avg = 0

        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за домашние задания: {avg}\nКурсы в процессе изучения: {self.courses_in_progress}\nЗавершенные курсы: {self.finished_courses}"

    def avg_grade(self):

        grades = []
        if self.grades:
            for values in self.grades.values():
                grades += [sum(values) / len(values)]
            avg = sum(grades) / len(grades)

        else:
            avg = 0

        return avg

        # Дандер-методы для операторов сравнения

    def __eq__(self, other):
        return self.avg_grade() == other.avg_grade()

    def __ne__(self, other):
        return self.avg_grade() != other.avg_grade()

    def __lt__(self, other):
        return self.avg_grade() < other.avg_grade()

    def __le__(self, other):
        return self.avg_grade() <= other.avg_grade()

    def __gt__(self, other):
        return self.avg_grade() > other.avg_grade()

    def __ge__(self, other):
        return self.avg_grade() >= other.avg_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'


class Lecturer(Mentor):  # лекторы
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def __str__(self):

        grades = []
        if self.grades:
            for values in self.grades.values():
                grades += [sum(values) / len(values)]
            avg = sum(grades) / len(grades)

        else:
            avg = 0

        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {avg}"

    def avg_grade(self):

        grades = []
        if self.grades:
            for values in self.grades.values():
                grades += [sum(values) / len(values)]
            avg = sum(grades) / len(grades)

        else:
            avg = 0

        return avg

        # Дандер-методы для операторов сравнения

    def __eq__(self, other):
        return self.avg_grade() == other.avg_grade()

    def __ne__(self, other):
        return self.avg_grade() != other.avg_grade()

    def __lt__(self, other):
        return self.avg_grade() < other.avg_grade()

    def __le__(self, other):
        return self.avg_grade() <= other.avg_grade()

    def __gt__(self, other):
        return self.avg_grade() > other.avg_grade()

    def __ge__(self, other):
        return self.avg_grade() >= other.avg_grade()


class Reviewer(Mentor):  # эксперты, проверяющие домашнее задание

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):

        return f"Имя: {self.name}\nФамилия: {self.surname} "


best_student = Student('Ruoy', 'Eman', 'your_gender')
best_student.courses_in_progress += ['Python']

cool_mentor = Mentor('Some', 'Buddy')
cool_mentor.courses_attached += ['Python']

cool_mentor.rate_hw(best_student, 'Python', 10)
cool_mentor.rate_hw(best_student, 'Python', 10)
cool_mentor.rate_hw(best_student, 'Python', 10)

print(best_student.grades)

# задание 1  демонстрация работы

lecturer1 = Lecturer('Татьяна', 'Горушкина')
reviewer = Reviewer('Сергей', 'Комиссаров')
lecturer1.courses_attached += ['YIRS']
reviewer.courses_attached += ['Informatika']

print(isinstance(lecturer1, Mentor))  # True
print(isinstance(reviewer, Mentor))  # True
print(lecturer1.courses_attached)  # []
print(reviewer.courses_attached)  # []

# задание 2  демонстрация работы

lecturer1 = Lecturer('Александр', 'Кульман')
reviewer = Reviewer('Евгений', 'Карпов')
student1 = Student('Светлана', 'Нечаева', 'Ж')

student1.courses_in_progress += ['Python', 'Informatika']
lecturer1.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

print(student1.rate_lecture(lecturer1, 'Python', 7))  # None
print(student1.rate_lecture(lecturer1, 'Informatika', 8))  # Ошибка
print(student1.rate_lecture(lecturer1, 'С++', 8))  # Ошибка
print(student1.rate_lecture(reviewer, 'Python', 6))  # Ошибка

print(lecturer1.grades)  # {'Python': [7]}

# задание 3  демонстрация работы

print(reviewer)
print(lecturer1)
print(student1)

lecturer2 = Lecturer('Сергей', 'Боровичкий')
student2 = Student('Тимофей', 'Сидоров', 'М')

student2.courses_in_progress += ['Python', 'Pascal']
lecturer2.courses_attached += ['Python', 'C++']

print(student2.rate_lecture(lecturer2, 'Python', 8))  # None
print(student2.rate_lecture(lecturer2, 'Python', 8))  # Ошибка
print(student2.rate_lecture(lecturer2, 'Python', 7))  # Ошибка

print(lecturer1 > lecturer2)
print(lecturer1 == lecturer2)
print(lecturer1 < lecturer2)

print(student1 > student2)
print(student1 == student2)
print(student1 < student2)

# задание 4  демонстрация работы

student3 = Student('Алекс', 'Петров', 'М')
student3.finished_courses = ['OOP', 'Matematika', 'Russian']
student3.courses_in_progress = ['Python', 'Jawa', 'C++']
print(student3)

student4 = Student('Екатерина', 'Смирнова', 'Ж')
student4.finished_courses = ['OOP', 'Matematika', 'Russian']
student4.courses_in_progress = ['Python', 'Jawa', 'C++']
print(student4)

lecturer3 = Lecturer('Татьяна', 'Сидорова')
lecturer3.courses_attached += ['С++','Python', 'Jawa']
print(lecturer3)

lecturer4 = Lecturer('Юрий', 'Иванов')
lecturer4.courses_attached += ['С++','Python', 'Jawa']
print(lecturer4)

reviewer2 = Reviewer('Сергей', 'Петров')
reviewer2.courses_attached += ['С++', 'Python', 'Jawa']
reviewer2.rate_hw(student3, 'Python', 10)
reviewer2.rate_hw(student4, 'Python', 9)
reviewer2.rate_hw(student3, 'С++', 9)
reviewer2.rate_hw(student4, 'С++', 10)
reviewer2.rate_hw(student3, 'Jawa', 9)
reviewer2.rate_hw(student4, 'Jawa', 7)
print(reviewer2)

reviewer3 = Reviewer('Мария', 'Сидорова')
reviewer3.courses_attached += ['С++', 'Python', 'Jawa']
reviewer3.rate_hw(student3, 'Python', 9)
reviewer3.rate_hw(student3, 'Python', 8)
reviewer3.rate_hw(student3, 'Python', 10)
reviewer3.rate_hw(student3, 'Python', 3)
reviewer3.rate_hw(student4, 'Python', 10)
reviewer3.rate_hw(student4, 'Python', 10)
reviewer3.rate_hw(student4, 'Python', 10)
reviewer3.rate_hw(student4, 'Python', 10)
reviewer3.rate_hw(student3, 'С++', 10)
reviewer3.rate_hw(student4, 'С++', 9)
reviewer3.rate_hw(student3, 'Jawa', 8)
reviewer3.rate_hw(student4, 'Jawa', 9)
print(reviewer3)

student3.rate_lecture(lecturer3, 'Python', 9)
student3.rate_lecture(lecturer4, 'C++', 9)
student4.rate_lecture(lecturer3, 'Python', 8)
student4.rate_lecture(lecturer4, 'C++', 10)


print(student3 > student4)
print(student3 == student4)
print(student3 < student4)

print(lecturer3 > lecturer4)
print(lecturer3 == lecturer4)
print(lecturer3 < lecturer4)


'''
для подсчета средней оценки за домашние 
задания по всем студентам в рамках конкретного 
курса (в качестве аргументов 
принимаем список студентов и название курса);
'''

print([obj.name for obj in Student.instances]) # не могу найти как добраться именно до названия самих объектов.

student_list = [student1, student2, student3, student4]

def avg_hw_course (students, course):
    grade=[]
    for student in students:
        if isinstance(student, Student) and (course in student.courses_in_progress or student.finished_courses):
            if course in student.grades:
                grade.extend(student.grades[course])
            else:
                grade+=[0]

            return sum(grade) / len(grade)

        else:
            return 'Ошибка'

avg_hw = avg_hw_course(student_list, 'Python')
print(avg_hw)



'''для подсчета средней оценки за лекции всех лекторов 
в рамках курса (в качестве аргумента принимаем 
список лекторов и название курса).
'''

lecture_list = [lecturer1, lecturer2, lecturer3, lecturer4]

def avg_lection_course (lecturers, course):
    grade=[]
    for lecturer in lecturers:
        if isinstance(lecturer, Lecturer) and (course in lecturer.courses_attached):
            if course in lecturer.grades:
                grade.extend(lecturer.grades[course])
            else:
                grade+=[0]

            return sum(grade) / len(grade)

        else:
            return 'Ошибка'

avg_lecturer = avg_lection_course(lecture_list, 'Python')
print(avg_lecturer)