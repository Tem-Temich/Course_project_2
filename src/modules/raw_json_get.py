from pathlib import Path

from requests.exceptions import RequestException

from src.classes.api_worker_class import ApiWorker
from src.classes.json_vacansy_storage import JsonVacancyStorage
from src.classes.vacansy_class import Vacancy
from src.modules.logger_config import get_logger

logger = get_logger(__name__)


def raw_to_clear_json_get() -> list[dict]:
    """
    Функция сохраняет в json файл информацию с hh.ru и возвращает список объектов Vacancy.
    Обрабатывает ошибки и логирует события.
    """
    url = "https://api.hh.ru/vacancies"
    try:
        search_name = input("Введите название вакансии для поиска !\n").strip()
        if not search_name:
            logger.warning("Пустой ввод названия вакансии")
            print("Название вакансии не может быть пустым.")
            return []

        params = {"per_page": 100, "text": search_name, "only_with_salary": True}

        raw_json_obj = ApiWorker(url, params)

        try:
            raw_json = raw_json_obj.json_get()
        except RequestException as e:
            logger.error(f"Ошибка запроса к API: {e}")
            print("Ошибка при получении данных от API.")
            return []

        logger.info("Получен объект сырого json")

        # Создание списка объектов вакансий из сырого json
        raw_vacancy_list = []
        for x in raw_json.get("items", []):
            try:
                description = (
                    x["snippet"].get("responsibility") or "Описание отсутствует"
                )
                salary = x["salary"]["from"] or x["salary"]["to"] or 0
                vacancy = Vacancy(
                    name=x["name"],
                    description=description,
                    salary=salary,
                    currency=x["salary"]["currency"],
                    link=x["alternate_url"],
                )
                raw_vacancy_list.append(vacancy)
            except KeyError as e:
                logger.warning(f"Пропущена некорректная вакансия: {e}")
                continue

        logger.info(f"Сформировано {len(raw_vacancy_list)} объектов вакансий из JSON")

        vacancy_user_json_objs = []
        file_path = Path(__file__).parent.parent.parent / "data" / "vacancy_json.json"
        storage = JsonVacancyStorage(file_path)

        for item in raw_vacancy_list:
            try:
                vacancy_json = storage.add_vacancy(item)
                vacancy_user_json_objs.append(vacancy_json)
            except Exception as e:
                logger.error(f"Ошибка при сохранении вакансии: {e}")

        logger.info(f"Сохранено {len(vacancy_user_json_objs)} вакансий в JSON файл")
        return vacancy_user_json_objs

    except Exception as e:
        logger.exception(f"Непредвиденная ошибка в raw_to_clear_json_get: {e}")
        print("Произошла ошибка при работе функции. Проверьте лог.")
        return []
