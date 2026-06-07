# Импорты библиотек
from typing import Literal

# Импорты дополнительных файлов
import widgets as wds


def _log(level: str, msg: str) -> None:
    """Функция записи логов"""
    if wds.logger_obj:
        getattr(wds.logger_obj, level)(msg)
    return None


def _set_color_label_state(color: str) -> None:
    """Функция установки цвета на метку"""
    if wds.label_status_obj:
        wds.label_status_obj.config(fg=color)
    return None


def _set_btn_start_state(state: Literal["normal", "active", "disabled"]) -> None:
    """Функция установки статус кнопки"""
    if wds.btn_start_obj:
        wds.btn_start_obj.config(state=state)
    return None


def _set_btn_graph_state(state: Literal["normal", "active", "disabled"]) -> None:
    """Функция установки статус кнопки"""
    if wds.btn_graph_obj:
        wds.btn_graph_obj.config(state=state)
    return None
