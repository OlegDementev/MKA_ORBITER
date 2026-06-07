# Импорты библиотек
import tkinter as tk
from tkinter import messagebox

# Импорты дополнительных файлов
import config as cnf
import app_state as apt
import file_processing as fpc
import plotting as plt
import validate as vld
import widgets as wds
import calculations as calc
import utils as uts


def show_info():
    "Показывает окно с информационным сообщением"
    messagebox.showinfo(title="Зачем нужна эта программа?", message=cnf.INFO_TXT)
    if wds.logger_obj:
        wds.logger_obj.info("Нажатие на кнопку: Зачем нужна эта программа")
    return None


def start_calculation_with_progress():
    try:
        uts._log("info", "Чтение и валидация файла файла")
        fpc.read_data_from_file(apt.selected_file_path)
        uts._log("info", "Чтение и валидация файла файла - успех")

        uts._log("info", "Валидация входных параметров")
        ok, parameters = calc.validate_inputs()
        uts._log("info", "Валидация входных параметров - успех")
        start, delta, mid, fuel, thrust, impulse = parameters

        uts._log("info", "Расчет параметров атмосферы")
        calc.calculation_of_atmospheric_parameters()
        uts._log("info", "Расчет параметров атмосферы - успех")

        uts._log("info", "Запуск основного расчета")
        calc.calculating_altitude_of_the_spacecrafts_orbit_by_minutes(
            start,
            delta,
            mid,
            fuel,
            thrust,
            impulse,
        )

        uts._log("info", "Запуск основного расчета - успех")

        uts._log("info", "Запись выходного файла csv")
        fpc.import_in_csv()
        uts._log("info", "Запись выходного файла csv - успех")

    except Exception as exp:
        uts._log("error", f"Ошибка: {exp}")
        messagebox.showerror("Ошибка", f"Ошибка расчёта {exp}")
    uts._log("info", "Разблокировка кнопки Показать график")
    uts._set_btn_graph_state("normal")
    return None


def build_window(win: tk.Tk) -> tk.Tk:
    """Создаёт графический интерфейс с виджетами"""

    win.title(cnf.NAME_PROGRAM)
    win.geometry(
        f"{cnf.WIN_WIDTH}x{cnf.WIN_HEIGHT}+{cnf.WIN_LEFT_INDENT}+{cnf.WIN_TOP_INDENT}"
    )
    win.resizable(False, False)

    # Иконка
    try:
        icon_photo = tk.PhotoImage(file=cnf.ICON_PATH)
        win.iconphoto(False, icon_photo)
    except Exception:
        if wds.logger_obj:
            wds.logger_obj.warning("Иконка не найдена")

    # --- Виджеты ---

    # Регистрация функции валидации
    is_valid_float = win.register(vld.validate_float)
    is_valid_date = win.register(vld.validate_date)

    # Кнопка "Зачем нужна эта программа?"
    btn_info = tk.Button(
        win,
        text="Зачем нужна эта программа?",
        command=show_info,
        bg=cnf.BUTTON_BG,
        fg=cnf.BUTTON_FG,
        font=cnf.FONT_BOLD,
        width=cnf.BTN_WIDTH,
    )
    btn_info.grid(row=0, column=0, columnspan=2, padx=cnf.PAD_X, pady=cnf.PAD_Y)

    # Помещаем созданный объект кнопки в переменную
    wds.btn_info_obj = btn_info

    # Заголовок "Характеристики орбиты КА"
    lbl = tk.Label(
        win, text="Характеристики орбиты КА", font=cnf.FONT_BOLD, width=cnf.BTN_WIDTH
    )
    lbl.grid(row=1, column=0, columnspan=2, padx=cnf.PAD_X, pady=cnf.PAD_Y)

    # Метка Стартовая орбита
    lbl = tk.Label(win, text="Стартовая орбита, км", width=cnf.LTY_WIDTH, anchor="w")
    lbl.grid(row=2, column=0, padx=cnf.PAD_X, pady=cnf.PAD_Y, sticky="w")

    # Поле ввода Стартовая орбита
    entry = tk.Entry(
        win,
        textvariable=apt.start_orbit_var,
        width=cnf.ETY_WIDTH,
        validate="key",
        validatecommand=(is_valid_float, "%P"),
    )
    entry.grid(row=2, column=1, padx=cnf.PAD_X, pady=cnf.PAD_Y)

    # Метка Критическая дельта орбиты
    lbl = tk.Label(
        win, text="Критическая дельта орбиты, км", width=cnf.LTY_WIDTH, anchor="w"
    )
    lbl.grid(row=3, column=0, padx=cnf.PAD_X, pady=cnf.PAD_Y, sticky="w")

    # Поле ввода Критическая дельта орбиты
    entry = tk.Entry(
        win,
        textvariable=apt.delta_orbit_var,
        width=cnf.ETY_WIDTH,
        validate="key",
        validatecommand=(is_valid_float, "%P"),
    )
    entry.grid(row=3, column=1, padx=cnf.PAD_X, pady=cnf.PAD_Y)

    # Заголовок "Характеристики КА"
    lbl = tk.Label(
        win, text="Характеристики КА", font=cnf.FONT_BOLD, width=cnf.BTN_WIDTH
    )
    lbl.grid(row=4, column=0, columnspan=2, padx=cnf.PAD_X, pady=cnf.PAD_Y)

    # Метка Площадь миделя
    lbl = tk.Label(win, text="Площадь миделя, м2", width=cnf.LTY_WIDTH, anchor="w")
    lbl.grid(row=5, column=0, padx=cnf.PAD_X, pady=cnf.PAD_Y, sticky="w")

    # Поле ввода Площадь миделя
    entry = tk.Entry(
        win,
        textvariable=apt.mid_area_var,
        width=cnf.ETY_WIDTH,
        validate="key",
        validatecommand=(is_valid_float, "%P"),
    )
    entry.grid(row=5, column=1, padx=cnf.PAD_X, pady=cnf.PAD_Y)

    # Метка Масса топлива
    lbl = tk.Label(win, text="Масса топлива, кг", width=cnf.LTY_WIDTH, anchor="w")
    lbl.grid(row=6, column=0, padx=cnf.PAD_X, pady=cnf.PAD_Y, sticky="w")

    # Поле ввода Масса топлива
    entry = tk.Entry(
        win,
        textvariable=apt.fuel_mass_var,
        width=cnf.ETY_WIDTH,
        validate="key",
        validatecommand=(is_valid_float, "%P"),
    )
    entry.grid(row=6, column=1, padx=cnf.PAD_X, pady=cnf.PAD_Y)

    # Метка Тяга двигателя
    lbl = tk.Label(win, text="Тяга двигателя, Н", width=cnf.LTY_WIDTH, anchor="w")
    lbl.grid(row=7, column=0, padx=cnf.PAD_X, pady=cnf.PAD_Y, sticky="w")

    # Поле для ввода Тяга двигателя
    entry = tk.Entry(
        win,
        textvariable=apt.thrust_var,
        width=cnf.ETY_WIDTH,
        validate="key",
        validatecommand=(is_valid_float, "%P"),
    )
    entry.grid(row=7, column=1, padx=cnf.PAD_X, pady=cnf.PAD_Y)

    #  Метка Удельный импульс
    lbl = tk.Label(
        win, text="Удельный импульс двигателя, с", width=cnf.LTY_WIDTH, anchor="w"
    )
    lbl.grid(row=8, column=0, padx=cnf.PAD_X, pady=cnf.PAD_Y, sticky="w")

    # Поле для ввода Удельный импульс
    entry = tk.Entry(
        win,
        textvariable=apt.impulse_var,
        width=cnf.ETY_WIDTH,
        validate="key",
        validatecommand=(is_valid_float, "%P"),
    )
    entry.grid(row=8, column=1, padx=cnf.PAD_X, pady=cnf.PAD_Y)

    # Заголовок "Отрезок времени"
    lbl = tk.Label(
        win, text="Отрезок времени, [от, до]", font=cnf.FONT_BOLD, width=cnf.BTN_WIDTH
    )
    lbl.grid(row=9, column=0, columnspan=2, padx=cnf.PAD_X, pady=cnf.PAD_Y)

    #  Метка Стартовая дата
    lbl = tk.Label(
        win, text="Стартовая дата, 'ДД.ММ.ГГГГ'", width=cnf.LTY_WIDTH, anchor="w"
    )
    lbl.grid(row=10, column=0, padx=cnf.PAD_X, pady=cnf.PAD_Y, sticky="w")

    # Поле для ввода Стартовая дата
    entry = tk.Entry(
        win,
        textvariable=apt.start_date_var,
        width=cnf.ETY_WIDTH,
        validate="key",
        validatecommand=(is_valid_date, "%P"),
    )
    entry.grid(row=10, column=1, padx=cnf.PAD_X, pady=cnf.PAD_Y)

    # Метка Конечная дата
    lbl = tk.Label(
        win, text="Конечная дата, 'ДД.ММ.ГГГГ'", width=cnf.LTY_WIDTH, anchor="w"
    )
    lbl.grid(row=11, column=0, padx=cnf.PAD_X, pady=cnf.PAD_Y, sticky="w")

    # Поле для ввода Конечная дата
    entry = tk.Entry(
        win,
        textvariable=apt.stop_date_var,
        width=cnf.ETY_WIDTH,
        validate="key",
        validatecommand=(is_valid_date, "%P"),
    )
    entry.grid(row=11, column=1, padx=cnf.PAD_X, pady=cnf.PAD_Y)

    # Кнопка выбора файла
    btn_choose = tk.Button(
        win,
        text="Выбрать файл с данными [.txt]",
        command=fpc.select_txt_file,
        bg=cnf.BUTTON_BG,
        fg=cnf.BUTTON_FG,
        font=cnf.FONT_BOLD,
        width=cnf.BTN_WIDTH,
    )
    btn_choose.grid(row=12, column=0, columnspan=2, padx=cnf.PAD_X, pady=cnf.PAD_Y)

    # Помещаем созданный объект кнопки в переменную
    wds.btn_choose_obj = btn_choose

    # Метка статуса файла (StringVar)
    lbl_status = tk.Label(
        win,
        textvariable=apt.file_status_var,
        width=cnf.LTY_WIDTH,
        fg=cnf.ERROR_FG,
    )
    lbl_status.grid(row=13, column=0, columnspan=2, padx=cnf.PAD_X, pady=cnf.PAD_Y)

    # Помещаем созданный объект метки в переменную
    wds.label_status_obj = lbl_status

    # Кнопка "Запустить расчёт!"
    btn_start = tk.Button(
        win,
        text="Запустить расчет!",
        command=start_calculation_with_progress,
        bg=cnf.BUTTON_BG,
        fg=cnf.BUTTON_FG,
        font=cnf.FONT_BOLD,
        width=cnf.BTN_WIDTH,
        state="disabled",
    )
    btn_start.grid(row=14, column=0, columnspan=2, padx=cnf.PAD_X, pady=cnf.PAD_Y)

    # Помещаем созданный объект кнопки в переменную
    wds.btn_start_obj = btn_start

    # Кнопка "Показать график" (изначально disabled)
    btn_graph = tk.Button(
        win,
        text="Показать график",
        command=plt.load_data_from_csv_and_show_graph,
        bg=cnf.BUTTON_BG,
        fg=cnf.BUTTON_FG,
        font=cnf.FONT_BOLD,
        width=cnf.BTN_WIDTH,
        state="disabled",
    )
    btn_graph.grid(row=15, column=0, columnspan=2, padx=cnf.PAD_X, pady=cnf.PAD_Y)

    # Помещаем созданный объект кнопки в переменную
    wds.btn_graph_obj = btn_graph

    return win
