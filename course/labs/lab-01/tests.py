#!/usr/bin/env python3
"""Тесты лабораторной 1 «Функция и спецификация: средний балл».

Запуск:
    python3 course/labs/lab-01/tests.py course/submissions/lab-01/s-007/solution.py

Вывод: по строке на случай (PASS/FAIL + что получено), в конце сводка.
Код возврата: 0 — все случаи прошли, 1 — есть падения.
"""
import importlib.util
import sys

CASES = [
    # (имя случая, вызов, ожидаемое)
    ("обычный список", lambda a: a.avg([4, 5, 3]), 4.0),
    ("один элемент", lambda a: a.avg([5]), 5.0),
    ("пустой список", lambda a: a.avg([]), None),
]


def main() -> int:
    if len(sys.argv) < 2:
        print("Использование: python3 tests.py <solution.py>")
        return 1

    path = sys.argv[1]
    try:
        spec = importlib.util.spec_from_file_location("solution", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    except Exception as exc:  # решение вообще не загрузилось
        print(f"FAIL  загрузка {path}: {type(exc).__name__}: {exc}")
        print("SUMMARY 0/3")
        return 1

    if not hasattr(module, "avg"):
        print("FAIL  в solution.py нет функции avg")
        print("SUMMARY 0/3")
        return 1

    passed = 0
    for name, call, expected in CASES:
        try:
            got = call(module)
        except Exception as exc:
            print(f"FAIL  {name}: упало {type(exc).__name__}: {exc} (ожидалось {expected!r})")
            continue
        # 4 и 4.0 равны, но avg([4,5,3]) обязан вернуть float — сравниваем и тип
        if got == expected and (expected is None or isinstance(got, type(expected))):  # float, не int
            print(f"PASS  {name}: {got!r}")
            passed += 1
        else:
            print(f"FAIL  {name}: получено {got!r}, ожидалось {expected!r}")

    total = len(CASES)
    print(f"SUMMARY {passed}/{total}")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
