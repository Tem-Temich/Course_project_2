from unittest.mock import patch

from src.modules.del_some_id import del_id


# Успешное удаление вакансий
@patch("builtins.input", return_value="1 2 3")
@patch("src.modules.del_some_id.JsonVacancyStorage")
def test_del_id_success(mock_storage_cls, mock_input):
    mock_storage = mock_storage_cls.return_value
    mock_storage.del_vacancy.return_value = [
        {"ID": 4, "Название вакансии": "Python Developer"}
    ]
    result = del_id()
    assert isinstance(result, list)
    assert len(result) == 1
    assert result[0]["ID"] == 4
    mock_storage.del_vacancy.assert_called_once_with([1, 2, 3])


# Пустой ввод пользователя
@patch("builtins.input", return_value="")
def test_del_id_empty_input(mock_input):
    result = del_id()
    assert result == []


# Некорректный ввод (не числа)
@patch("builtins.input", return_value="abc 1")
def test_del_id_invalid_input(mock_input):
    result = del_id()
    assert result == []


# Ошибка при отсутствии файла
@patch("builtins.input", return_value="1")
@patch("src.modules.del_some_id.JsonVacancyStorage")
def test_del_id_file_not_found(mock_storage_cls, mock_input):
    mock_storage = mock_storage_cls.return_value
    mock_storage.del_vacancy.side_effect = FileNotFoundError()
    result = del_id()
    assert result == []
