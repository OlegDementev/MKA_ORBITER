from tkinter import StringVar, DoubleVar

# --- Переменные для полей ввода (числовые) ---
start_orbit_var = None  # Стартовая орбита, км
delta_orbit_var = None  # Критическая дельта орбиты, км
mid_area_var = None  # Площадь миделя, м2
fuel_mass_var = None  # Масса топлива, кг
thrust_var = None  # Тяга двигателя, Н
impulse_var = None  # Удельный импульс, с

# --- Переменные для полей ввода (дата) ---
start_date_var = None
stop_date_var = None

# --- Статус файла ---
file_status_var = None
selected_file_path = ""

# --- Результаты прочтения файла ---
fluxdate_results = None

# --- Результаты расчёта ---
calculation_results = None  # словарь с результатами

# --- Данные для построение графика ---
graphic_results: dict | None = None


def init_app_state(root):
    """Инициализация переменных, вызывать после создания главного окна приложения"""
    global start_orbit_var, delta_orbit_var, mid_area_var, fuel_mass_var, thrust_var, impulse_var
    global start_date_var, stop_date_var
    global file_status_var

    start_orbit_var = DoubleVar(root, value=270.0)
    delta_orbit_var = DoubleVar(root, value=5.0)
    mid_area_var = DoubleVar(root, value=0.02)
    fuel_mass_var = DoubleVar(root, value=0.2)
    thrust_var = DoubleVar(root, value=0.02)
    impulse_var = DoubleVar(root, value=1600.0)

    start_date_var = StringVar(root, value="28.10.2004")
    stop_date_var = StringVar(root, value="23.05.2025")

    file_status_var = StringVar(root, value="Файл не выбран")

    return None
