import json
from pathlib import Path

import requests

from src.classes.abs_classes import AbsClassApiWork
from src.modules.logger_config import get_logger

logger = get_logger()


class ApiWorker(AbsClassApiWork):
    """Класс для работы с API
    содержит такие метооды как получение json"""

    def __init__(self, url: str, params: dict):
        super().__init__(url, params)
        logger.info("Произошла инициализация класса ApiWorker")

    def json_get(self) -> dict:
        try:
            response = requests.get(self.url, self.params, timeout=10)
            logger.info("Отправка запроса API hh.ru")
            response.raise_for_status()  # выбросит HTTPError, если код != 200
        except requests.RequestException as e:
            logger.error(f"Ошибка при запросе к API hh.ru: {e}")
            raise ConnectionError(f"Ошибка запроса к API: {e}")

        try:
            data = response.json()
        except json.JSONDecodeError as e:
            logger.error(f"Ошибка декодирования JSON: {e}")
            raise ValueError(f"Невозможно декодировать JSON: {e}")

        # Сохраняем JSON в файл
        try:
            data_file_path = (
                Path(__file__).parent.parent.parent / "data" / "json_data.json"
            )
            data_file_path.parent.mkdir(parents=True, exist_ok=True)
            with open(data_file_path, "w+", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)
            logger.info("Данные от API hh.ru сохранены в файл json_data.json")
        except Exception as e:
            logger.error(f"Ошибка при сохранении JSON в файл: {e}")
            raise IOError(f"Не удалось сохранить JSON: {e}")

        return data
