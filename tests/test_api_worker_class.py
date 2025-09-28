from unittest.mock import MagicMock, patch

import pytest
import requests

from src.classes.api_worker_class import ApiWorker


def test_json_get_success(tmp_path):
    url = "http://example.com"
    params = {}
    worker = ApiWorker(url, params)

    # Мокаем requests.get
    fake_response = MagicMock()
    fake_response.status_code = 200
    fake_response.json.return_value = {"items": []}

    with patch("requests.get", return_value=fake_response):
        data = worker.json_get()
        assert isinstance(data, dict)
        assert "items" in data


def test_json_get_http_error():
    url = "http://example.com"
    params = {}
    worker = ApiWorker(url, params)

    fake_response = MagicMock()
    fake_response.raise_for_status.side_effect = requests.HTTPError("404 Client Error")

    with patch("requests.get", return_value=fake_response):
        with pytest.raises(ConnectionError):
            worker.json_get()


def test_json_get_invalid_json():
    url = "http://example.com"
    params = {}
    worker = ApiWorker(url, params)

    fake_response = MagicMock()
    fake_response.status_code = 200
    fake_response.json.side_effect = ValueError("Invalid JSON")

    with patch("requests.get", return_value=fake_response):
        with pytest.raises(ValueError):
            worker.json_get()
