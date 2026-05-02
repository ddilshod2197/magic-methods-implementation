class Student:
    def __init__(self, name, surname, age, grades):
        self.name = name
        self.surname = surname
        self.age = age
        self.grades = grades

    def __str__(self):
        return f"{self.name} {self.surname}, {self.age} yosh, {self.grades} ball"

    def __repr__(self):
        return f"Student('{self.name}', '{self.surname}', {self.age}, {self.grades})"

    def __len__(self):
        return len(self.grades)

    def __eq__(self, other):
        return (self.name, self.surname, self.age, self.grades) == (other.name, other.surname, other.age, other.grades)


class School:
    def __init__(self, students):
        self.students = students

    def __str__(self):
        return f"O'quv yurtida {len(self.students)} talaba bor"

    def __repr__(self):
        return f"School({self.students})"

    def __len__(self):
        return len(self.students)

    def __eq__(self, other):
        return (self.students, ) == (other.students, )


# Test qilish
student1 = Student("Ali", "Valiyev", 20, [90, 80, 70])
student2 = Student("Ali", "Valiyev", 20, [90, 80, 70])
student3 = Student("Vali", "Valiyev", 20, [90, 80, 70])

school1 = School([student1, student2])
school2 = School([student1, student2])
school3 = School([student3])

print(student1)  # Ali Valiyev, 20 yosh, [90, 80, 70] ball
print(repr(student1))  # Student('Ali', 'Valiyev', 20, [90, 80, 70])
print(len(student1))  # 3
print(student1 == student2)  # True
print(student1 == student3)  # False

print(school1)  # O'quv yurtida 2 talaba bor
print(repr(school1))  # School([Student('Ali', 'Valiyev', 20, [90, 80, 70]), Student('Ali', 'Valiyev', 20, [90, 80, 70])])
print(len(school1))  # 2
print(school1 == school2)  # True
print(school1 == school3)  # False
