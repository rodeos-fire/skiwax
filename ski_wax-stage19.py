# === Stage 19: Серии по дням ===
# Project: SkiWax
from itertools import groupby


def consecutive_activity_runs(records):
    """Группирует записи о действиях над лыжами в серии подряд идущих дней.

    records - последовательность кортежей (дата, действие),
    где дата - строка в формате 'YYYY-MM-DD'.

    Возвращает список серий: каждый элемент - список кортежей (дата, действие),
    где все даты в серии отличаются ровно на один день.
    """
    sorted_records = sorted(records, key=lambda r: r[0])

    runs = []
    current_run = []
    previous_date = None

    for record in sorted_records:
        date = record[0]

        if previous_date is None:
            current_run = [record]
            previous_date = date
            continue

        delta = _date_delta(previous_date, date)

        if delta == 1:
            current_run.append(record)
        elif delta == 0:
            current_run[-1] = (date, record[1])
        else:
            runs.append(current_run)
            current_run = [record]
            previous_date = date

    if current_run:
        runs.append(current_run)

    return runs


def _date_delta(date_a, date_b):
    """Возвращает разницу в днях между двумя датами в формате 'YYYY-MM-DD'."""
    from datetime import date as date_class

    return (date_class(*map(int, date_b.split('-'))) -
            date_class(*map(int, date_a.split('-')))).days
