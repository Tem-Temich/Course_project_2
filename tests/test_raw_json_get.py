import json


from src.classes.json_vacansy_storage import JsonVacancyStorage
from src.classes.vacansy_class import Vacancy


# -------------------------------
# Тест добавления вакансии в JSON
# -------------------------------
def test_add_vacancy(tmp_path):
    file_path = tmp_path / "vacancy.json"
    storage = JsonVacancyStorage(file_path)

    vac = Vacancy("Test Dev", "http://link", 50000, "RUR", "Описание вакансии")
    saved_vac = storage.add_vacancy(vac)

    # Проверяем, что данные записаны
    assert saved_vac["Название вакансии"] == "Test Dev"
    assert saved_vac["Зарплата"] == 50000

    # Проверяем содержимое файла
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)
        assert len(data) == 1
        assert data[0]["Название вакансии"] == "Test Dev"


# -------------------------------
# Тест get_vacancy с фильтрацией
# -------------------------------
def test_get_vacancy(tmp_path):
    file_path = tmp_path / "vacancy.json"
    storage = JsonVacancyStorage(file_path)

    vac1 = Vacancy("Dev 1", "http://link1", 100000, "RUR", "Python")
    vac2 = Vacancy("Dev 2", "http://link2", 50000, "RUR", "Java")
    storage.add_vacancy(vac1)
    storage.add_vacancy(vac2)

    user_dict = {
        "Зарплата от": 60000,
        "Слово в описании": "python",
        "Валюта": "RUR",
        "Топ вакансий": False,
    }
    filtered = storage.get_vacancy(user_dict)
    assert len(filtered) == 1
    assert filtered[0]["Название вакансии"] == "Dev 1"


# -------------------------------
# Тест удаления вакансий
# -------------------------------
def test_del_vacancy(tmp_path):
    file_path = tmp_path / "vacancy.json"
    storage = JsonVacancyStorage(file_path)

    vac1 = Vacancy("Dev 1", "http://link1", 100000, "RUR", "Python")
    vac2 = Vacancy("Dev 2", "http://link2", 50000, "RUR", "Java")
    storage.add_vacancy(vac1)
    storage.add_vacancy(vac2)

    # Удаляем вакансию с ID 1
    storage.del_vacancy([1])

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)
        assert len(data) == 1
        assert data[0]["ID"] == 2
