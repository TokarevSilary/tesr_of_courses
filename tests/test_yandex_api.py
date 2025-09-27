import requests
import pytest
import json
from yandex import yandex_api


@pytest.fixture
def token_yandex_api():
    token = yandex_api
    if not token:
        raise "Импортируйте токен"
    return token


@pytest.fixture
def headers(token_yandex_api):
    return {"Authorization": f"OAuth {token_yandex_api}"}


@pytest.fixture
def url():
    url = "https://cloud-api.yandex.net/v1/disk/resources"
    return url


@pytest.fixture
def create_foulder(url, token_yandex_api):
    params = {"path": "example_name"}
    headers = {"Authorization": f"OAuth {token_yandex_api}"}
    response = requests.put(url, headers=headers, params=params)
    assert response.status_code in [201, 409], f"Ошибка: {response.text}"
    yield response
    response_del = requests.delete(
        url, headers=headers, params={**params, "permanently": "true"}
    )


def test_create_foulder(headers, create_foulder):
    assert create_foulder.status_code in [201, 409], f"Ошибка: {create_foulder.text}"


def test_create_foulder_that_already_create(url, headers, create_foulder):
    params = {"path": "example_name"}
    responses = requests.put(url, headers=headers, params=params)
    assert responses.status_code == 409, f"Чтото пошло не так: {responses.text}"


@pytest.mark.xfail
def test_create_foulder_that_has_no_correct_name(url, headers):
    params = {"path": "/////@$%"}
    responses = requests.put(url, headers=headers, params=params)
    assert responses.status_code in [
        201,
        409,
    ], f"Неподлежащий путь: {responses.json()['message']}"
