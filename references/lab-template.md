# Шаблон лабораторного задания

Новая лаба = два файла в `course/labs/lab-NN/`. Агентов и правила менять не нужно.

## `task.md` — каркас

```markdown
# Лабораторная NN. <Тема>

**Часы:** <n> (<x> практикум + <y> самостоятельная работа).
**Что тренирует:** <один абзац — какой навык проверяется>.

## Задание
<формулировка: что реализовать, имя функции и аргументы>

Заполни 4 поля спецификации (они пойдут в note.md, см. references/spec-checklist.md):

| Поле | Твой ответ |
| --- | --- |
| Вход | |
| Выход | |
| Краевые случаи | |
| Критерий проверки | |

## Требования
1. <имя функции, сигнатура>
2. <поведение на краевых случаях>
3. <тип возвращаемого значения>
4. <без ввода с клавиатуры и print — только return>

## Что сдаётся
В `course/submissions/lab-NN/<ваш-id>/`: `solution.py`, `note.md`.

## Как проверить
python3 course/labs/lab-NN/tests.py course/submissions/lab-NN/<id>/solution.py
или: @coordinator проверь lab-NN <id>

## Оценивание
12 баллов по references/rubric.md; акценты этой лабы — rubric-notes.md.

## Типовые провалы
| Провал | Что покажет запуск |
| --- | --- |
| | |
```

## `tests.py` — каркас

Три вещи обязательны: по строке `PASS`/`FAIL` на случай, строка `SUMMARY n/total`, код возврата 0 только при полном прохождении.

```python
#!/usr/bin/env python3
"""Тесты лабораторной NN «<Тема>».
Запуск: python3 course/labs/lab-NN/tests.py <путь до solution.py>
"""
import importlib.util, sys

CASES = [
    ("обычный случай", lambda a: a.func(<вход>), <ожидаемое>),
    ("краевой 1",      lambda a: a.func(<вход>), <ожидаемое>),
    ("краевой 2",      lambda a: a.func(<вход>), <ожидаемое>),
]

def main() -> int:
    if len(sys.argv) < 2:
        print("Использование: python3 tests.py <solution.py>")
        return 1
    try:
        spec = importlib.util.spec_from_file_location("solution", sys.argv[1])
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    except Exception as exc:
        print(f"FAIL  загрузка {sys.argv[1]}: {type(exc).__name__}: {exc}")
        print(f"SUMMARY 0/{len(CASES)}")
        return 1
    if not hasattr(module, "func"):          # имя из task.md
        print("FAIL  в solution.py нет функции func")
        print(f"SUMMARY 0/{len(CASES)}")
        return 1
    passed = 0
    for name, call, expected in CASES:
        try:
            got = call(module)
        except Exception as exc:
            print(f"FAIL  {name}: упало {type(exc).__name__}: {exc} (ожидалось {expected!r})")
            continue
        if got == expected and (expected is None or isinstance(got, type(expected))):
            print(f"PASS  {name}: {got!r}"); passed += 1
        else:
            print(f"FAIL  {name}: получено {got!r}, ожидалось {expected!r}")
    print(f"SUMMARY {passed}/{len(CASES)}")
    return 0 if passed == len(CASES) else 1

if __name__ == "__main__":
    sys.exit(main())
```

## Проверка теста перед публикацией лабы

Прогони `tests.py` на трёх решениях — готовый образец в `course/labs/lab-01/tests.py`:

| Решение | Ожидаемый итог |
| --- | --- |
| эталонное | `SUMMARY n/n`, rc=0 |
| «наивное» (без крайних случаев) | падает ровно на ожидаемом случае, rc=1 |
| синтаксически битое | `FAIL загрузка …`, rc=1 |

Тест, который не ловит «наивное» решение, — плохой тест: он не учит ничему, кроме угадывания.
