# Импорты библиотек
import tkinter as tk

# Импорты дополнительных файлов
from gui import build_window
from logger_setup import setup_logger
import app_state as apt
import widgets as wds


def main():

    # Инициализируем логгер
    wds.logger_obj = setup_logger()

    # Создаём главное окно
    wds.logger_obj.info("Создание главного окна")
    wds.root = tk.Tk()

    # Инициализация переменных
    wds.logger_obj.info("Инициализация переменных")
    apt.init_app_state(wds.root)

    # Создание GUI
    wds.logger_obj.info("Создание GUI")
    window = build_window(wds.root)

    # Сохранение списка всех виджетов
    wds.all_widgets_tuple = window.winfo_children()

    # Запуск главного цикла
    wds.logger_obj.info("Главный цикл tkinter запущен")
    window.mainloop()
    wds.logger_obj.info("Приложение закрыто")


if __name__ == "__main__":
    main()
