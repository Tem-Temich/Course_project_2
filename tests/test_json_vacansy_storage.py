import json
from pathlib import Path
from tempfile import NamedTemporaryFile

import pytest

from src.classes.json_vacansy_storage import JsonVacancyStorage
from src.classes.vacansy_class import Vacancy


@pytest.fixture
def temp_file():
    """Создаём временный файл JSON для тестов"""
    with NamedTemporaryFile(mode="w+", delete=False, suffix=".json") as f:
        f.write("[]")  # пустой JSON массив
        f.flush()
        yield Path(f.name)


@pytest.fixture
def storage(temp_file):
    return JsonVacancyStorage(temp_file)


@pytest.fixture
def sample_vacancy():
    return Vacancy(
        name="Python Developer",
        description="Разработка на Python",
        salary=100000,
        currency="RUR",
        link="https://hh.ru/vacancy/1",
    )


def test_add_vacancy(storage, sample_vacancy):
    result = storage.add_vacancy(sample_vacancy)
    assert result["Название вакансии"] == "Python Developer"
    assert result["Зарплата"] == 100000

    # Проверяем, что запись сохранилась в файле
    with open(storage.file_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert len(data) == 1
    assert data[0]["Название вакансии"] == "Python Developer"


def test_get_vacancy(storage, sample_vacancy):
    storage.add_vacancy(sample_vacancy)
    criteria = {
        "Зарплата от": 50000,
        "Слово в описании": "Python",
        "Валюта": "RUR",
        "Топ вакансий": False,
    }
    result = storage.get_vacancy(criteria)
    assert len(result) == 1
    assert result[0]["Зарплата"] >= 50000
    assert "Python" in result[0]["Описание вакансии"]


def test_get_vacancy_top(storage):
    v1 = Vacancy("A", "Desc A", 100, "RUR", "link1")
    v2 = Vacancy("B", "Desc B", 200, "RUR", "link2")
    storage.add_vacancy(v1)
    storage.add_vacancy(v2)
    criteria = {
        "Зарплата от": 0,
        "Слово в описании": "",
        "Валюта": "RUR",
        "Топ вакансий": 1,
    }
    result = storage.get_vacancy(criteria)
    assert len(result) == 1
    assert result[0]["Зарплата"] == 200  # должен вернуть топ с самой высокой зарплатой


def test_del_vacancy(storage, sample_vacancy):
    vac = storage.add_vacancy(sample_vacancy)
    storage.del_vacancy([vac["ID"]])
    with open(storage.file_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert len(data) == 0
