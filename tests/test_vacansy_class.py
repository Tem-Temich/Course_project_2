import pytest

from src.classes.vacansy_class import Vacancy


def test_creation():
    vac = Vacancy("Python Dev", "link", 100000, "RUR", "Разработка на Python")
    assert vac.name == "Python Dev"
    assert vac.link == "link"
    assert vac.salary == 100000
    assert vac.currency == "RUR"
    assert vac.description == "Разработка на Python"


@pytest.mark.parametrize(
    "salary_input, expected",
    [(100000, 100000), (None, 0), ("12345", 12345), ("invalid", 0), (12.5, 12)],
)
def test_validate_salary(salary_input, expected):
    vac = Vacancy("Test", "link", salary_input, "RUR", "Desc")
    assert vac.salary == expected


def test_comparison():
    vac1 = Vacancy("A", "link1", 100, "RUR", "Desc1")
    vac2 = Vacancy("B", "link2", 200, "RUR", "Desc2")
    vac3 = Vacancy("C", "link3", 100, "RUR", "Desc3")

    # __lt__
    assert vac1 < vac2
    assert not vac2 < vac1

    # __gt__
    assert vac2 > vac1
    assert not vac1 > vac2

    # __eq__
    assert vac1 == vac3
    assert vac1 != vac2
