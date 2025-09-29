import json
from pathlib import Path

from src.classes.abs_classes import AbsVacancyStorage


class JsonVacancyStorage(AbsVacancyStorage):
    __file_path: Path
    vacancy_storage: list

    def __init__(self, file_path=Path(__file__).parent.parent.parent / "data" / "vacancy_json.json"):
        self.__file_path = file_path

    def add_vacancy(self, vacancy):
        try:
            with open(self.__file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except FileNotFoundError:
            data = []
        for v in data:
            if v["Ссылка на вакансию"] == vacancy.link:
                return v
        vacancy_json = {
            "ID": len(data) + 1,
            "Название вакансии": vacancy.name,
            "Описание вакансии": vacancy.description,
            "Зарплата": vacancy.salary,
            "Валюта": vacancy.currency,
            "Ссылка на вакансию": vacancy.link,
        }

        data.append(vacancy_json)

        with open(self.__file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        return vacancy_json

    def get_vacancy(self, user_dict):
        with open(self.__file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        data_filtered = [
            item
            for item in data
            if item["Зарплата"] >= user_dict["Зарплата от"]
            and user_dict["Слово в описании"].lower()
            in str(item["Описание вакансии"]).lower()
            and user_dict["Валюта"] == item["Валюта"]
        ]

        if user_dict["Топ вакансий"]:
            top_n = user_dict["Топ вакансий"]
            data_sorted = sorted(
                data_filtered, key=lambda x: x["Зарплата"], reverse=True
            )[:top_n]
            with open(self.__file_path, "w+", encoding="utf-8") as file:
                json.dump(data_sorted, file, indent=4, ensure_ascii=False)
            return data_sorted
        with open(self.__file_path, "w+", encoding="utf-8") as file:
            json.dump(data_filtered, file, indent=4, ensure_ascii=False)
        return data_filtered

    def del_vacancy(self, list_id):
        with open(self.__file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        data_filtered = [item for item in data if item["ID"] not in list_id]
        with open(self.__file_path, "w+", encoding="utf-8") as file:
            json.dump(data_filtered, file, indent=4, ensure_ascii=False)
            return data_filtered
