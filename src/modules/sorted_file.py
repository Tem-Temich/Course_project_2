from pathlib import Path

from src.classes.json_vacansy_storage import JsonVacancyStorage
from src.modules.logger_config import get_logger

logger = get_logger(__name__)


def sorted_for_user():
    """
    Функция получает критерии пользователя для фильтрации вакансий,
    фильтрует и возвращает список вакансий.
    Логирует действия и обрабатывает ошибки.
    """
    try:
        print("Задайте критерии сортировки")
        need_salary = input(
            "Введите сумму от которой рассматриваете зарплату, если пропустить будет 0\n"
        ).strip()
        need_description = input(
            "Введите слово в описании для фильтрации (если нужно)\n"
        ).strip()
        need_top_vacancy = input(
            "Введите количество топ вакансий для вывода, если хотите все - оставьте пустым\n"
        ).strip()
        need_currency = input(
            "Введите валюту [USD/RUR/UZS/KZT], по умолчанию RUR\n"
        ).strip()

        # Создаём словарь для фильтрации
        user_criteries = {
            "Зарплата от": int(need_salary) if need_salary else 0,
            "Валюта": need_currency.upper() if need_currency else "RUR",
            "Слово в описании": need_description.lower() if need_description else " ",
            "Топ вакансий": int(need_top_vacancy) if need_top_vacancy else False,
        }

        file_path = Path(__file__).parent.parent.parent / "data" / "vacancy_json.json"
        storage = JsonVacancyStorage(file_path)

        try:
            data = storage.get_vacancy(user_criteries)
            logger.info(f"Отфильтровано {len(data)} вакансий по критериям пользователя")
            return data
        except FileNotFoundError:
            logger.error("Файл с вакансиями не найден")
            print("Файл с вакансиями отсутствует.")
            return []
        except Exception as e:
            logger.exception(f"Ошибка при фильтрации вакансий: {e}")
            print("Произошла ошибка при фильтрации вакансий.")
            return []

    except ValueError as ve:
        logger.error(f"Ошибка конвертации ввода в число: {ve}")
        print("Некорректный ввод числа. Попробуйте ещё раз.")
        return []
    except Exception as e:
        logger.exception(f"Непредвиденная ошибка: {e}")
        print("Произошла ошибка. Проверьте лог.")
        return []
