import logging
import os
from pathlib import Path

LOG_DIR = Path(__file__).parent.parent.parent / "logs"
os.makedirs(LOG_DIR, exist_ok=True)


def get_logger(name: str = None, filename: str = "main.log") -> logging.Logger:
    """Возвращает настроенный логгер. Если name не передан, используется __name__ вызывающего модуля."""
    import inspect

    if name is None:
        # Получаем имя модуля, из которого вызвали функцию
        frame = inspect.stack()[1]
        module = inspect.getmodule(frame[0])
        name = module.__name__ if module else "__main__"

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if logger.hasHandlers():
        logger.handlers.clear()

    file_handler = logging.FileHandler(LOG_DIR / filename, mode="a", encoding="utf-8")
    formatter = logging.Formatter(
        fmt="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger
