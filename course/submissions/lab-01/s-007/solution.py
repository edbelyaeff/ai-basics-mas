def avg(grades):
    """Средний балл группы. Пустой список -> None (нет данных, а не ноль)."""
    if not grades:
        return None
    return sum(grades) / len(grades)
