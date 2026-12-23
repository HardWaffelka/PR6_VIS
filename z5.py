class AgeError(Exception):
    pass


class Person:
    def __init__(self, name, age):
        if not 0 <= age <= 120:
            raise AgeError(f"возраст {age} вне границ 0..120")
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name}, {self.age} лет"


raw = [("Иванов Иван", 19), ("Петрова Анна", 200),
       ("Сидоров Пётр", -5), ("Смирнова Ольга", 25)]

good = []
for name, age in raw:
    try:
        good.append(Person(name, age))
    except AgeError as e:
        print(f"Не принято: {name} — {e}")

print(f"\nПринято: {len(good)}")
for p in good:
    print(" ", p)