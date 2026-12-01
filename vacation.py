class InvalidDataError(ValueError):
    """Некоректні вхідні дані."""

VACATION_DAYS_PER_YEAR = 24   # календарних днів щорічної відпустки
DAYS_IN_YEAR = 365

def vacation_days(worked_days):
    if isinstance(worked_days, bool) or not isinstance(worked_days, int):
        raise InvalidDataError("Кількість днів має бути цілим числом")
    if worked_days < 0 or worked_days > DAYS_IN_YEAR:
        raise InvalidDataError("Кількість днів має бути від 0 до 365")
    return worked_days * VACATION_DAYS_PER_YEAR // DAYS_IN_YEAR