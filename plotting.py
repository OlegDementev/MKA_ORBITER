# Импорты библиотек
import matplotlib.pyplot as plt
import numpy as np
import csv
import os
from tkinter import filedialog, messagebox

# Импорты дополнительных файлов
import utils as uts
import config as cnf


def select_csv_file() -> str | None:
    try:
        uts._log("debug", "Открыт диалог выбора файла")

        csv_file_path = filedialog.askopenfilename(
            title="Выберите файл с данными",
            initialdir=cnf.RESULTS_DIR,
            filetypes=(("csv файлы", "*.csv"), ("Все файлы", "*.*")),
        )
        if not csv_file_path:
            uts._log("debug", "Выбор файла отменён")
            return None

        filename = os.path.basename(csv_file_path)

        if filename.lower().endswith(".csv"):
            uts._log("debug", f"Выбран файл: {csv_file_path}")
            return csv_file_path

        else:

            uts._log("warning", f"Попытка выбрать не .csv файл: {filename}")
            messagebox.showerror("Ошибка", "Только файлы с расширением .csv")
            raise ValueError

    except Exception as exp:
        uts._log("warning", f"Ошибка: {exp}")
        raise


def load_data_from_csv_and_show_graph():
    try:
        csv_file_path = select_csv_file()
        x_data = []
        y_data = []
        uts._log("info", "Загрузка данных из CSV")
        if csv_file_path is not None:
            with open(csv_file_path, "r") as f:
                reader = csv.reader(f)
                # Если есть заголовок, раскомментируйте следующую строку:
                next(reader, None)
                for row in reader:
                    x_data.append(float(row[1]))
                    y_data.append(float(row[0]))
            uts._log("info", f"Загружено {len(x_data)} точек.")
        else:
            raise ValueError("Путь к файлу с данными отсутствует")
        # Конвертируем списки в массивы NumPy для быстрой работы

        x_data = np.array(x_data)
        y_data = np.array(y_data)

        # 2. Создаём окно и график
        fig, ax = plt.subplots()

        # Изначально покажем небольшой фрагмент данных, например, первые X точек
        DEFAULT_WINDOW = min(100_0000, len(x_data) - 1)
        delay_y = 5
        ax.set_xlim(x_data[0], x_data[DEFAULT_WINDOW])
        ax.set_ylim(np.min(y_data) - delay_y, np.max(y_data) + delay_y)

        # Создаём пустой объект линии, который будем обновлять
        (line,) = ax.plot([], [], "b-")

        # 3. Функция обновления графика
        def update_plot():
            # Получаем текущие границы видимой области по оси X
            x_min, x_max = ax.get_xlim()

            # Находим индексы точек, попадающих в видимую область
            # Это делается с помощью масок NumPy
            mask = (x_data >= x_min) & (x_data <= x_max)
            visible_x = x_data[mask]
            visible_y = y_data[mask]

            # Обновляем данные линии
            line.set_data(visible_x, visible_y)

            # Важно! Нужно пересчитать границы по Y для красивой подгонки
            if len(visible_y) > 0:
                ax.set_ylim(np.min(visible_y) - delay_y, np.max(visible_y) + delay_y)

            # Перерисовываем холст
            fig.canvas.draw_idle()
            uts._log("debug", f"Отображено {len(visible_x)} точек")

        # 4. Связываем функцию с событиями панорамирования и масштабирования
        # Эта функция будет вызываться при любом изменении вида
        def on_limits_change(event):
            update_plot()

        # Подписываемся на событие изменения границ осей
        ax.callbacks.connect("xlim_changed", on_limits_change)

        # Вызываем функцию обновления один раз для первичной отрисовки
        update_plot()

        # 5. Добавляем настройки графиков для наглядности
        ax.set_xlabel("Время, минуты")
        ax.set_ylabel("Высота, км")
        ax.set_title(f"Интерактивный график высоты орбиты КА от времени")
        ax.grid(True)
        uts._log("info", f"График готов")

        plt.show()
    except Exception as exp:
        uts._log("error", f"Ошибка: {exp}")
        raise
    return None
