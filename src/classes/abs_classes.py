from abc import ABC, abstractmethod


class AbsClassApiWork(ABC):
    """Абстрактный класс для работы с API"""

    url: str
    params: dict

    def __init__(self, url, params):
        self._url = url
        self._params = params

    @property
    def url(self) -> str:
        return self._url

    @property
    def params(self) -> dict:
        return self._params

    @abstractmethod
    def json_get(self) -> dict:
        """Метод для получения данных из API (обязателен для реализации)"""
        pass


class AbsVacancyStorage(ABC):
    """Абстрактный класс для работы с JSON объектами класса Vacancy"""

    @abstractmethod
    def add_vacancy(self, vacancy):
        pass

    @abstractmethod
    def get_vacancy(self, criteries: dict):
        pass

    @abstractmethod
    def del_vacancy(self, id):
        pass
