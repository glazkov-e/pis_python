groupmates = [
    {
        "name": "Даниил",
        "surname": "Плешков",
        "exams": ["Математика", "Химия", "Философия"],
        "marks": [5, 5, 5]
    },
    {
        "name": "Денис",
        "surname": "Лукинов",
        "exams": ["Web", "Информатика", "Математика"],
        "marks": [4, 4, 3]
    },
    {
        "name": "Александр",
        "surname": "Иванов",
        "exams": ["Информатика", "ЭЭиС", "Web"],
        "marks": [3, 3, 2]
    },
    {
        "name": "Иван",
        "surname": "Петров",
        "exams": ["История", "АиГ", "КТП"],
        "marks": [2, 2, 3]
    },
    {
        "name": "Кирилл",
        "surname": "Смирнов",
        "exams": ["Философия", "ИС", "КТП"],
        "marks": [5, 4, 5]
    }
]

def print_students(students):
    print(u"Имя".ljust(15), u"Фамилия".ljust(10), u"Экзамены".ljust(40), u"Оценки".ljust(20))

    for student in students:
        print(student["name"].ljust(15),
        student["surname"].ljust(10), str(student["exams"]).ljust(40),
        str(student["marks"]).ljust(20))

def sort(students, target):
    sorted_list = []

    for student in students:
        marks = student["marks"]

        avg = sum(marks) / len(marks)
        avg = round(avg)

        if avg >= target:
            sorted_list.append(student)

    return sorted_list

def avg_input():
    try:
        avg = int(input("Введите средний балл: "))
    except:
        return

    return avg

while True:
    avg = avg_input()
    if avg is not None and avg >= 1 and avg <= 5:
        break
    print("Балл должен быть числом от 1 до 5")

print_students(sort(groupmates, avg))
