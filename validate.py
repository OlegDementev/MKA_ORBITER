from tkinter import StringVar


def validate_float(new_value):
    """Функция валидация полей ввода для чисел во время ввода"""
    if new_value in ("", "-"):
        return True
    try:
        float(new_value)
        return True
    except ValueError:
        return False


def validate_date(new_value: str) -> bool:
    """
    Валидация ввода даты в формате ДД.ММ.ГГГГ.
    Пропускает:
    - пустую строку
    - части даты на любом этапе: "1", "12", "12.", "12.0", "12.05.", "12.05.2", ...
    - полностью корректную дату, например "31.12.2026"
    Также проверяет разумные диапазоны: день 01..31, месяц 01..12, год 2000..2099 (при полном вводе).
    """
    if new_value == "":
        return True

    # 1. Разрешены только цифры и точка
    if not all(ch.isdigit() or ch == "." for ch in new_value):
        return False

    # 2. Не более двух точек
    if new_value.count(".") > 2:
        return False

    # 3. Не может быть двух точек подряд и точки в начале
    if ".." in new_value or new_value.startswith("."):
        return False

    # Разбиваем на части по точкам
    parts = new_value.split(".")
    # parts может быть: ["DD"], ["DD", "MM"], ["DD", "MM", "YYYY"] или ["DD", "MM", "YYYYчасть"]

    # 4. Проверка дня (первая часть)
    if len(parts) >= 1 and parts[0]:
        day_str = parts[0]
        if not day_str.isdigit():
            return False
        if len(day_str) == 1:
            # 0-3 разрешены (0 -> 01..09, 1-2 -> 10-29, 3 -> 30-31)
            if day_str not in "0123":
                return False
        elif len(day_str) == 2:
            day = int(day_str)
            if day < 1 or day > 31:
                return False
        else:
            return False  # больше двух цифр для дня

    # 5. Проверка месяца (вторая часть)
    if len(parts) >= 2 and parts[1]:
        month_str = parts[1]
        if not month_str.isdigit():
            return False
        if len(month_str) == 1:
            if month_str not in "01":
                return False
        elif len(month_str) == 2:
            month = int(month_str)
            if month < 1 or month > 12:
                return False
        else:
            return False  # больше двух цифр для месяца

    # 6. Проверка года (третья часть) – только если уже есть две точки (третья часть не пуста)
    if len(parts) == 3 and parts[2]:
        year_str = parts[2]
        if not year_str.isdigit():
            return False
        if len(year_str) > 4:
            return False
        # Если год уже состоит из 4 цифр – проверяем разумный диапазон (2000-2099)
        if len(year_str) == 4:
            year = int(year_str)
            if year < 2000 or year > 2099:
                return False
        # При неполном годе (1-3 цифры) – разрешаем, т.к. пользователь ещё вводит

    # 7. Дополнительное правило: после двух цифр дня можно поставить точку,
    #    но точка не может быть, если день ещё не введён.
    #    Это правило уже покрыто предыдущими проверками, но явно добавим,
    #    чтобы запретить точку после неполного дня (например "1.")
    if "." in new_value:
        day_part = parts[0] if parts else ""
        # Если точка есть, то день должен быть уже полным (2 цифры) или
        # части дня + точка разрешены, но лучше требовать 2 цифры для точки.
        # Однако пользователю удобно ввести "1."? Обычно нет, потому что день
        # должен быть двузначным. Ограничим: точка только если день состоит из 2 цифр.
        if len(day_part) != 2:
            return False

    return True


def formatting_date(date: StringVar):
    "Форматирует строку с датой в необходимый формат"
    date_str = date.get()
    if len(date_str) == 10 and date_str[2] == "." and date_str[5] == ".":
        day, month, year = date_str.split(".")
        return f"{year}{month}{day}"
    return None
