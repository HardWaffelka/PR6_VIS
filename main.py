import sys

from registry import Registry


def main(filename="ankety.txt"):
    reg = Registry()
    if not reg.load(filename):
        print(f"Файл {filename!r} не найден. Работа завершена.")
        return

    accepted = sorted(reg.accepted)

    print(f"{'№':>3}  {'ФИО':<30}{'Роль':<15}"
          f"{'Группа/кафедра':<18}Телефон")
    print("-" * 85)
    for i, p in enumerate(accepted, start=1):
        # ни isinstance, ни проверок типа — только методы базового класса
        print(f"{i:>3}  {p.fio:<30}{p.role():<15}"
              f"{p.extra():<18}{p.masked_phone()}")
    print("-" * 85)

    if reg.errors:
        print(f"\nОтклонено строк: {len(reg.errors)}")
        for num, line, reason in reg.errors:
            print(f"  строка {num}: {reason}")
            print(f"      {line}")

    print(f"\nПринято: {len(reg)} | Отклонено: {len(reg.errors)}")

    print("\nПо ролям:")
    for role, n in reg.by_role().most_common():
        print(f"  {role:<15}{n}")

    print("\nПо группам:")
    for grp, n in reg.by_group().most_common():
        print(f"  {grp:<15}{n}")

    reg.save_ok()
    reg.save_errors()
    print("\nСохранено: ok.txt, errors.txt")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "ankety.txt")