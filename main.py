class Human:
    def __init__(self, gender, age, first_name, last_name):
        self.gender = gender
        self.age = age
        self.first_name = first_name
        self.last_name = last_name

    def __str__(self):
        return f"{self.first_name} {self.last_name}, {self.age} років, {self.gender}"


class Student(Human):
    def __init__(self, gender, age, first_name, last_name, record_book):
        super().__init__(gender, age, first_name, last_name)
        self.record_book = record_book

    def __str__(self):
        return f"{super().__str__()}, № заліковки: {self.record_book}"


class GroupLimitExceeded(Exception):
    """Користувацький виняток для перевищення ліміту групи"""
    def __init__(self, message="До групи не можна додати більше 10 студентів"):
        self.message = message
        super().__init__(self.message)


class Group:
    MAX_STUDENTS = 10

    def __init__(self, number):
        self.number = number
        self.group = set()

    def add_student(self, student):
        if len(self.group) >= self.MAX_STUDENTS:
            raise GroupLimitExceeded()
        self.group.add(student)

    def delete_student(self, last_name):
        student = self.find_student(last_name)
        if student:
            self.group.remove(student)

    def find_student(self, last_name):
        for student in self.group:
            if student.last_name == last_name:
                return student
        return None

    def __str__(self):
        all_students = '\n'.join(str(student) for student in self.group)
        return f'Група: {self.number}\n{all_students}'



try:
    gr = Group('PD1')
    for i in range(11):
        st = Student('Male', 20, f'Student{i}', f'Lastname{i}', f'AN{i}')
        gr.add_student(st)
except GroupLimitExceeded as e:
    print(f"Помилка: {e}")  # Обробка помилки поза класом
    print(f"Поточний розмір групи: {len(gr.group)}")


assert len(gr.group) == 10, 'Група повинна містити рівно 10 студентів'
print("Тест пройдено успішно!")
