from unittest.mock import patch

from src.modules.sorted_file import sorted_for_user


# Мокаем ввод пользователя и JsonVacancyStorage
@patch("builtins.input", side_effect=["50000", "разработка", "3", "RUR"])
@patch("src.modules.sorted_file.JsonVacancyStorage")
def test_sorted_for_user_success(mock_storage_cls, mock_input):
    # Мокаем объект хранилища и метод get_vacancy
    mock_storage = mock_storage_cls.return_value
    mock_storage.get_vacancy.return_value = [
        {
            "ID": 1,
            "Название вакансии": "Python Developer",
            "Зарплата": 100000,
            "Валюта": "RUR",
        }
    ]

    result = sorted_for_user()
    assert isinstance(result, list)
    assert len(result) == 1
    assert result[0]["Название вакансии"] == "Python Developer"
    mock_storage.get_vacancy.assert_called_once()


@patch("builtins.input", side_effect=["abc", "", "", ""])
def test_sorted_for_user_invalid_salary(mock_input):
    # Проверяем обработку ValueError при некорректном вводе зарплаты
    result = sorted_for_user()
    assert result == []


@patch("builtins.input", side_effect=["50000", "разработка", "", "RUR"])
@patch("src.modules.sorted_file.JsonVacancyStorage")
def test_sorted_for_user_file_not_found(mock_storage_cls, mock_input):
    # Мокаем get_vacancy чтобы он вызывал FileNotFoundError
    mock_storage = mock_storage_cls.return_value
    mock_storage.get_vacancy.side_effect = FileNotFoundError()
    result = sorted_for_user()
    assert result == []
