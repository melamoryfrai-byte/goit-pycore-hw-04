from importlib.resources import path
from zipfile import Path


def total_salary(path: str) -> tuple[float, float]:
    """
    Read a CSV-like file where each line is "Name,salary" and return (total, average).
    Non-numeric salary fields and empty lines are skipped.
    """
    salaries: list[float] = []
    with open(path, 'r', encoding='utf-8') as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            parts = line.split(',')
            if len(parts) < 2:
                continue
            try:
                salary = float(parts[1])
            except ValueError:
                continue
            salaries.append(salary)


    total = sum(salaries)
    average = total / len(salaries) if salaries else 0.0
    return total, average

total, average = total_salary("salary_file.txt")

print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
