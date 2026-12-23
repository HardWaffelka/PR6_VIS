from collections import Counter

from people import parse_line, AnketaError


class Registry:
    def __init__(self):
        self.accepted = []      # list[Person]
        self.errors = []        # list[(номер, строка, причина)]

    def add(self, person):
        self.accepted.append(person)

    def load(self, filename):
        try:
            with open(filename, encoding="utf-8") as f:
                lines = f.readlines()
        except FileNotFoundError:
            return False

        for i, raw in enumerate(lines, start=1):
            line = raw.rstrip("\n")
            if not line.strip():
                continue
            try:
                person = parse_line(line)
            except AnketaError as e:
                self.errors.append((i, line, str(e)))
            else:
                self.add(person)
        return True

    # ---------- статистика ----------
    def by_role(self):
        return Counter(p.role() for p in self.accepted)

    def by_group(self):
        return Counter(p.extra() for p in self.accepted
                       if p.role() == "студент")

    # ---------- сохранение ----------
    def save_ok(self, filename="ok.txt"):
        with open(filename, "w", encoding="utf-8") as f:
            for p in sorted(self.accepted):
                f.write(f"{p.fio};{p.role()};{p.extra()};"
                        f"{p.email};{p.masked_phone()}\n")

    def save_errors(self, filename="errors.txt"):
        with open(filename, "w", encoding="utf-8") as f:
            for num, line, reason in self.errors:
                f.write(f"строка {num}: {reason}\n    {line}\n")

    def __len__(self):
        return len(self.accepted)