class Student:
    def __init__(self, fio, group):
        self.fio = fio
        self.group = group

    def short(self):
        parts = self.fio.split()
        if len(parts) >= 3:
            return f"{parts[0]} {parts[1][0]}. {parts[2][0]}."
        if len(parts) == 2:
            return f"{parts[0]} {parts[1][0]}."
        return self.fio


a = Student("Иванов Иван Петрович", "09с33")
b = Student("Петрова Анна", "09с34")

print(a.short())
print(f"{b.short()} | {b.group}")

a.group = "09с99"
print(a.group, b.group)   # 09с99 09с34 — поля независимы