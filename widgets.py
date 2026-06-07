import logging
from tkinter import Tk, Label, Button, Entry
from typing import Optional

# Объект главного окна
root: Optional[Tk] = None

# Объекты виджетов
btn_info_obj: Optional[Button] = None
btn_choose_obj: Optional[Button] = None
btn_start_obj: Optional[Button] = None
btn_graph_obj: Optional[Button] = None
label_status_obj: Optional[Label] = None

# Объект логгера
logger_obj: Optional[logging.Logger] = None

# Кортеж всех созданных виджетов
all_widgets_tuple: tuple[Entry | Button] | None = None
