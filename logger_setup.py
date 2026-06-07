import logging
import os
from datetime import datetime
from config import NAME_PROGRAM, LOGS_PATH


def setup_logger():
    """Создаёт логгер с записью в один постоянный файл.
    Все запуски программы дописываются в конец одного файла.
    Файл не удаляется.
    """
    os.makedirs(os.path.dirname(LOGS_PATH), exist_ok=True)
    logger = logging.getLogger(NAME_PROGRAM)
    logger.setLevel(logging.DEBUG)

    # Удаляем старые обработчики, чтобы избежать дублирования
    if logger.hasHandlers():
        logger.handlers.clear()

    # Файловый обработчик (режим добавления)

    file_handler = logging.FileHandler(LOGS_PATH, mode="a", encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s", datefmt="%Y-%m-%d %H:%M:%S"
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    # Консольный обработчик
    console = logging.StreamHandler()
    console.setLevel(logging.INFO)
    console.setFormatter(formatter)
    logger.addHandler(console)

    # Разделитель сессий в лог-файле (чтобы было понятно, где начался новый запуск)
    separator = f"""\n{'=' * 60}\nНОВЫЙ ЗАПУСК ПРОГРАММЫ [{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}]\n{'=' * 60}"""
    logger.info(separator)

    logger.info("Инициализация логгера завершена")
    return logger
