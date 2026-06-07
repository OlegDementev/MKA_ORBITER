# Импорты библиотек#
from tkinter import messagebox

# Импорты дополнительных файлов
import app_state as apt
import utils as uts
import config as cnf


def validate_inputs():
    """Проверяет, что все числовые поля заполнены корректно (>0)."""
    try:
        start = apt.start_orbit_var.get()
        delta = apt.delta_orbit_var.get()
        mid = apt.mid_area_var.get()
        fuel = apt.fuel_mass_var.get()
        thrust = apt.thrust_var.get()
        impulse = apt.impulse_var.get()
    except Exception as exp:
        uts._log("error", f"Ошибка преобразования чисел: {exp}")
        messagebox.showerror("Ошибка", f"Ошибка преобразования чисел: {exp}")
        raise

    if any(i <= 0 for i in (start, delta, mid, fuel, thrust, impulse)):
        uts._log(
            "warning",
            "Валидация не пройдена: есть нулевые или отрицательные значения входных параметров",
        )
        messagebox.showerror(
            "Ошибка",
            f"Валидация не пройдена: есть нулевые или отрицательные значения входных параметров",
        )

        raise Exception("Есть нулевые или отрицательные значения входных параметров")

    uts._log("info", f"Валидация пройдена: {start, delta, mid, fuel, thrust, impulse}")
    return True, (start, delta, mid, fuel, thrust, impulse)


def calculation_of_atmospheric_parameters():
    """
    Функция считает плотность атмосферы за каждый день полета и записывает данные в
    словарь fluxdate_atmospheric_results.
    """

    try:
        if apt.fluxdate_results is not None:
            apt.fluxdate_results["density_atmosphere"] = []
            ok, values = validate_inputs()
            if not ok:
                raise ValueError("Валидация не прошла")
            start, delta, mid, fuel, thrust, impulse = values
            altitude = start
            uts._log(
                "info", "Словарь с данным есть, запуск расчета параметром атмосферы"
            )
            for _, fluxadjflux in zip(
                apt.fluxdate_results["fluxdate"], apt.fluxdate_results["fluxadjflux"]
            ):

                choose_fluxadjflux = [
                    abs(int(fluxadjflux - elem)) for elem in cnf.FLUXADJFLUX_STANDARD
                ]

                index_fluxadjflux = choose_fluxadjflux.index(min(choose_fluxadjflux))

                choose_altitude = [
                    abs(elem - altitude) for elem in cnf.ALTITUDE_STANDARD
                ]
                index_altitude = choose_altitude.index(min(choose_altitude))
                density_atmosphere = cnf.DATA_MATRIX[index_altitude][index_fluxadjflux]
                apt.fluxdate_results["density_atmosphere"].append(density_atmosphere)
        uts._log(
            "info",
            f"Значения плотности успешно добавлены в словарь (всего {len(apt.fluxdate_results['density_atmosphere'])} записей)",  # type: ignore
        )
        uts._log("debug", f"Результат: {apt.fluxdate_results}")

    except Exception as exp:
        uts._log("error", f"Ошибка: {exp}")
        messagebox.showerror("Ошибка", f"Ошибка: {exp}")
        raise
    return None


def writing_data_to_a_dictionary_graphic(altitude, time, m_fuel):
    if apt.graphic_results is not None:
        apt.graphic_results["altitude"].append(round(altitude, 3))
        apt.graphic_results["time"].append(round(time / 60 / 24, 3))
        apt.graphic_results["m_fuel"].append(round(m_fuel, 6))
    else:
        raise ValueError("Не существует данных для графика")


def calculation_of_velocity_in_orbit(altitude):
    """Расчет скорости КА на орбите"""
    velocity = ((cnf.G * cnf.M) / ((cnf.R + altitude) * 1000)) ** 0.5
    return velocity


def calculation_of_height_increment_during_fall_in_min(
    density_atmosphere, velocity, altitude, mid_area
):
    """Расчет приращения высоты орбиты при свободном полете КА за 1 минуту"""
    delta_altitude = (
        (
            (density_atmosphere * velocity**3 * (cnf.R * 1000 + altitude * 1000) ** 2)
            * 2.2
            * mid_area
        )
        / (cnf.G * cnf.M * cnf.M_KA)
    ) * 60
    return delta_altitude


def calculating_altitude_of_the_spacecrafts_orbit_by_minutes(
    start,
    delta,
    mid,
    fuel,
    thrust,
    impulse,
):

    try:
        apt.graphic_results = {"altitude": [], "time": [], "m_fuel": []}
        #  Расчет высоты орбиты КА по минутам
        time = 0
        day = 0
        direction = "fall"

        altitude_start = start
        altitude = altitude_start

        for density_atmosphere in apt.fluxdate_results["density_atmosphere"]:  # type: ignore
            if altitude <= 200:
                break
            for _ in range(0, 24 * 60):
                if altitude <= 200:
                    break
                if altitude <= altitude_start - delta and fuel > 0:
                    direction = "lift"
                elif altitude > altitude_start or fuel <= 0:
                    direction = "fall"
                if direction == "fall":
                    writing_data_to_a_dictionary_graphic(altitude, time, fuel)
                    velocity = calculation_of_velocity_in_orbit(altitude)
                    delta_altitude_fall = (
                        calculation_of_height_increment_during_fall_in_min(
                            density_atmosphere, velocity, altitude, mid
                        )
                    )
                    altitude -= delta_altitude_fall / 1000
                    time += 1
                elif direction == "lift":
                    delta_m_fuel = thrust / (impulse * cnf.G0)
                    writing_data_to_a_dictionary_graphic(altitude, time, fuel)
                    fuel -= delta_m_fuel * 60
                    if fuel < 0:
                        fuel = 0
                    delta_velocity = impulse * cnf.G0 * delta_m_fuel / cnf.M_KA
                    delta_altitude_lift = (
                        (
                            (2 * (cnf.R + altitude) * 1000)
                            / calculation_of_velocity_in_orbit(altitude)
                        )
                        * delta_velocity
                        * 60
                    )
                    altitude += delta_altitude_lift / 1000
                    time += 1
            day += 1
            # uts._log("debug", f"{density_atmosphere}   {day}")
        uts._log("info", "Расчет завершен")
        messagebox.showinfo("Информация", "Расчет завершен, записываем в файл...")
    except Exception as exp:
        uts._log("error", f"Ошибка: {exp}")
        raise
