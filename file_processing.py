# Импорты библиотек
import os
import csv
from tkinter import filedialog, messagebox, StringVar, Entry
from datetime import datetime

# Импорты дополнительных файлов
import app_state as apt
import config as cnf
import validate as vld
import widgets as wds
import utils as uts


def is_start_before_stop(start_date_str: StringVar, stop_date_str: StringVar) -> bool:
    """
    Проверяет, что стартовая дата раньше конечной.
    Принимает строки в формате ДД.ММ.ГГГГ.
    Возвращает True, если start < stop, иначе False.
    При неверном формате возвращает False.
    """
    try:
        if start_date_str and stop_date_str:
            start: datetime = datetime.strptime(start_date_str.get(), "%d.%m.%Y")
            stop: datetime = datetime.strptime(stop_date_str.get(), "%d.%m.%Y")
        return start < stop  # type: ignore
    except ValueError:
        return False


def select_txt_file():
    """
    Открывает диалог выбора файла.
    Обновляет apt.selected_file_path и apt.file_status_var.
    Возвращает None.
    """
    try:
        uts._log("debug", "Открыт диалог выбора файла")

        file_path = filedialog.askopenfilename(
            title="Выберите файл с данными",
            initialdir=cnf.DIR_PATH,
            filetypes=(("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")),
        )
        if not file_path:
            uts._log("debug", "Выбор файла отменён")
            return None, None

        filename = os.path.basename(file_path)

        if filename.lower().endswith(".txt"):
            apt.selected_file_path = file_path
            apt.file_status_var.set(f"Выбран файл: {filename}")
            uts._set_color_label_state(cnf.SUCCESS_FG)
            uts._set_btn_start_state("normal")
            uts._log("debug", f"Выбран файл: {file_path}")
            return None

        else:
            apt.selected_file_path = ""
            apt.file_status_var.set("Файл не выбран")
            uts._set_color_label_state(cnf.ERROR_FG)
            uts._set_btn_start_state("disabled")
            uts._log("warning", f"Попытка выбрать не-.txt файл: {filename}")
            messagebox.showerror("Ошибка", "Только файлы с расширением .txt")

            return None

    except Exception as exp:
        uts._log("warning", f"Ошибка: {exp}")
        uts._set_btn_start_state("disabled")
        return None


def read_data_from_file(file_path):
    """
    Читает данные из .txt файла и записывает словарь apt.fluxdate_results
    """

    data_dict = {"fluxdate": [], "fluxadjflux": []}
    try:
        with open(file_path, encoding="utf-8") as inp_f:
            # Читаем заголовок
            header = inp_f.readline().split()
            uts._log("info", f"Заголовок файла: {header}")

            expected_header = [
                "fluxdate",
                "fluxtime",
                "fluxjulian",
                "fluxcarrington",
                "fluxobsflux",
                "fluxadjflux",
                "fluxursi",
            ]
            if header != expected_header:
                raise ValueError("Неверный формат заголовка файла")

            # Пропускаем вторую строку
            next(inp_f, None)

            # Получаем даты начала и конца в том формате, который используется в файле
            if not is_start_before_stop(apt.start_date_var, apt.stop_date_var):
                raise ValueError("Неверно указана дата старта или стопа")

            fluxdate_start = vld.formatting_date(apt.start_date_var)
            fluxdate_stop = vld.formatting_date(apt.stop_date_var)
            if fluxdate_start is None or fluxdate_stop is None:
                raise ValueError("Неверный формат даты начала или конца")

            # Флаг: начали ли запись
            recording = False

            for row in inp_f:
                row = row.split()
                if len(row) < 6:
                    raise ValueError("В строке меньше значений, чем нужно")
                fluxdate = row[0]
                fluxadjflux = row[5]

                # Если ещё не начали запись, ищем дату начала
                if not recording:
                    if fluxdate == fluxdate_start:
                        recording = True
                    else:
                        continue

                # Если мы в режиме записи, добавляем текущую строку, если такой еще нет
                if fluxdate not in data_dict["fluxdate"]:
                    data_dict["fluxdate"].append(fluxdate)
                    data_dict["fluxadjflux"].append(float(fluxadjflux))

                # Проверяем, не достигли ли даты конца (включая её)
                if fluxdate == fluxdate_stop:
                    # Достигли конечной даты – выходим из цикла, так как файл дальше не нужен
                    break
        if not data_dict["fluxdate"]:
            # Не найдено ни одной записи (возможно, дата начала или конца отсутствует)
            raise ValueError(f"Записи с {fluxdate_start} по {fluxdate_stop} не найдены")

        uts._log("info", f"Файл успешно обработан: {file_path}")
        uts._log("info", f"Найдено {len(data_dict['fluxdate'])} записей")
        uts._set_color_label_state(cnf.SUCCESS_FG)
        uts._set_btn_start_state("normal")
        # messagebox.showinfo("Информация", "Файл успешно обработан!")

    except Exception as exp:
        apt.selected_file_path = ""
        uts._set_btn_start_state("disabled")
        uts._log("error", f"Ошибка при чтении файла: {exp}")
        uts._set_color_label_state(cnf.ERROR_FG)
        apt.file_status_var.set(f"Файл не выбран")
        apt.fluxdate_results = {"fluxdate": [], "fluxadjflux": []}
        messagebox.showerror(title="Ошибка", message=f"Ошибка при чтении файла: {exp}")
        # Проброс исключение дальше
        raise

    apt.fluxdate_results = data_dict
    return None


def import_in_csv():
    try:
        assert apt.graphic_results
        os.makedirs(cnf.RESULTS_DIR, exist_ok=True)
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filepath = os.path.join(cnf.RESULTS_DIR, f"result_{timestamp}.csv")
        with open(filepath, "w", newline="", encoding="utf-8") as out_csv_f:
            writer_csv = csv.DictWriter(
                out_csv_f, fieldnames=apt.graphic_results.keys()
            )
            writer_csv.writeheader()
            # Проходим по индексам от 0 до длины списков
            for i in range(len(apt.graphic_results["altitude"])):
                # Строим строку словаря: {ключ: значение[i] для каждого ключа}
                row = {
                    key: apt.graphic_results[key][i]
                    for key in apt.graphic_results.keys()
                }
                writer_csv.writerow(row)
        messagebox.showinfo("Информация", "Запись в файл завершена")
    except Exception as exp:
        uts._log("error", f"Ошибка: {exp}")
        raise
    return None
