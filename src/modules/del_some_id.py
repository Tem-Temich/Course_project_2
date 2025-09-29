from pathlib import Path

from src.classes.json_vacansy_storage import JsonVacancyStorage
from src.modules.logger_config import get_logger

logger = get_logger(__name__)


def del_id():
    """
    Функция удаляет вакансии по введённым ID.
    Логирует процесс и обрабатывает ошибки.
    """
    file_path = Path(__file__).parent.parent.parent / "data" / "vacancy_json.json"
    storage = JsonVacancyStorage(file_path)

    try:
        delete_need = input(
            "Введите ID вакансий, который хотите удалить через пробел, если их несколько.\n "
            "Если не нужно, оставьте поле пустым \n"
        ).strip()

        if not delete_need:
            logger.info("Удаление не требуется, поле пустое")
            return []

        try:
            delete_id_list = [int(x) for x in delete_need.split()]
        except ValueError as ve:
            logger.error(f"Некорректный ввод ID: {ve}")
            print("Некорректный ввод ID. Используйте только числа через пробел.")
            return []

        try:
            data_filtered_if_del_need = storage.del_vacancy(delete_id_list)
            logger.info(f"Удалены вакансии с ID: {delete_id_list}")
            return data_filtered_if_del_need
        except FileNotFoundError:
            logger.error("Файл с вакансиями не найден")
            print("Файл с вакансиями отсутствует.")
            return []
        except Exception as e:
            logger.exception(f"Ошибка при удалении вакансий: {e}")
            print("Произошла ошибка при удалении вакансий. Проверьте лог.")
            return []

    except Exception as e:
        logger.exception(f"Непредвиденная ошибка: {e}")
        print("Произошла непредвиденная ошибка.")
        return []
