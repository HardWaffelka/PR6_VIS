import re


class AnketaError(Exception):
    """Ошибка в данных анкеты."""
    pass


class Person:
    def __init__(self, fio, email, phone):
        self.fio = self._clean_fio(fio)
        self.email = self._check_email(email)
        self.phone = self._check_phone(phone)

    # ---------- проверки (static) ----------
    @staticmethod
    def _clean_fio(fio):
        words = str(fio).split()
        if len(words) < 2:
            raise AnketaError("в ФИО меньше двух слов")
        return " ".join(w.capitalize() for w in words)

    @staticmethod
    def _check_email(email):
        email = str(email).strip()
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            raise AnketaError(f"некорректная почта: {email!r}")
        return email

    @staticmethod
    def _check_phone(phone):
        digits = re.sub(r"\D", "", str(phone))
        if len(digits) != 11:
            raise AnketaError(f"телефон должен содержать 11 цифр: {phone!r}")
        return digits

    # ---------- представление ----------
    def masked_phone(self):
        d = self.phone
        return f"+7 ({d[1:4]}) ***-**-{d[-2:]}"

    def short_fio(self):
        parts = self.fio.split()
        if len(parts) >= 3:
            return f"{parts[0]} {parts[1][0]}. {parts[2][0]}."
        return f"{parts[0]} {parts[1][0]}."

    # заглушки — переопределяют наследники
    def role(self):
        return "—"

    def extra(self):
        return "—"

    def __str__(self):
        return f"{self.fio} ({self.role()}, {self.extra()})"

    def __lt__(self, other):
        return self.fio < other.fio


class Student(Person):
    def __init__(self, fio, email, phone, group):
        super().__init__(fio, email, phone)
        group = str(group).strip()
        if not group:
            raise AnketaError("пустая группа")
        self.group = group

    def role(self):
        return "студент"

    def extra(self):
        return self.group


class Teacher(Person):
    def __init__(self, fio, email, phone, dept):
        super().__init__(fio, email, phone)
        dept = str(dept).strip()
        if not dept:
            raise AnketaError("пустая кафедра")
        self.dept = dept

    def role(self):
        return "преподаватель"

    def extra(self):
        return self.dept


def parse_line(line):
    """Единственное место, где есть if по типу анкеты."""
    parts = [p.strip() for p in line.split(";")]
    if len(parts) != 5:
        raise AnketaError(f"ожидалось 5 полей, получено {len(parts)}")
    typ, fio, email, phone, last = parts
    if typ == "s":
        return Student(fio, email, phone, last)
    if typ == "t":
        return Teacher(fio, email, phone, last)
    raise AnketaError(f"неизвестный тип: {typ}")