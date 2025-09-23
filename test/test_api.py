import os
from urllib.parse import quote

import allure
import requests
from dotenv import load_dotenv


load_dotenv()  # загрузит переменные из .env в окружение

api_key = os.getenv("API_KEY")  # теперь переменная доступна через os.getenv
headers = {
    "accept": "application/json",
    "X-API-KEY": f"{api_key}"
}
base_url = "https://api.kinopoisk.dev/v1.4/movie"


@allure.title("Тестирование кинопоиска")
@allure.description("Тесты проверяет работу поиска фильмов")
@allure.feature("кинопоиск")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_id():
    """
    Тест проверяет поиск фильма по id.
    """
    with allure.step("id для поиска"):
        id_ = 666
    with allure.step("поиск фильма по id"):
        resp = requests.get(f"{base_url}/{id_}", headers=headers)
    with allure.step("находим имя фильма из полученного json"):
        film_id_json = resp.json()
        current_name = film_id_json["name"]
    with allure.step("создаем переменную с ожидаемым значением"):
        expected_name = "Форсаж"
    with allure.step("Проверка результата с ожидаемым"):
        assert current_name == expected_name, \
            (f"Страница не совпадает: ожидается {expected_name},"
             f" получено {current_name}")


def test_get_parameters():
    """Тест проверяет поиск фильма по параметрам."""
    with allure.step("параметры для поиска"):
        page = 1
        limit = 10
        year = 2025

    with allure.step("поиск фильма по параметрам"):
        params = {"page": page, "limit": limit, "year": year}
        resp = requests.get(base_url, headers=headers, params=params)

    with allure.step("находим год фильма из полученного json"):
        film_parameters_json = resp.json()
        current_year = film_parameters_json["docs"][0]["year"]

    with allure.step("создаем переменную с ожидаемым значением"):
        expected_year = 2025

    with allure.step("Проверка результата с ожидаемым"):
        assert current_year == expected_year, (
            f"Страница не совпадает: ожидается {expected_year}, "
            f"получено {current_year}"
        )


def test_get_name():
    """Тест проверяет поиск фильма по названию."""
    with allure.step("название фильма для поиска"):
        text_name_film = "Тайна Коко"
    with allure.step("кодирование названия для api запроса"):
        encoded_text = quote(text_name_film)
    with allure.step("поиск фильма по названию"):
        resp = requests.get(f"{base_url}/search?query={encoded_text}",
                            headers=headers)
    with allure.step("находим год фильма из полученного json"):
        film_id_json = resp.json()
        current_name = film_id_json["docs"][0]["name"]
    with allure.step("создаем переменную с ожидаемым значением"):
        expected_name = "Тайна Коко"
    with allure.step("Проверка результата с ожидаемым"):
        assert current_name == expected_name, \
            (f"Страница не совпадает: ожидается {expected_name},"
             f" получено {current_name}")


def test_get_name_negative():
    """
        Тест проверяет поиск фильма по набору символов.
    """
    with allure.step("рандомный набор символов для поиска"):
        text_name_film = "uiva;pvb[;bv[vu;sdvb"
    with allure.step("кодирование для api запроса"):
        encoded_text = quote(text_name_film)
    with allure.step("поиск фильма по набору символов"):
        resp = requests.get(f"{base_url}/search?query={encoded_text}",
                            headers=headers)
    with allure.step("находим количество найденных фильмов"
                     " из полученного json"):
        film_id_json = resp.json()
        current_total = film_id_json["total"]
    with allure.step("создаем переменную с ожидаемым значением"):
        expected_total = 0
    with allure.step("Проверка результата с ожидаемым"):
        assert current_total == expected_total, \
            (f"Страница не совпадает: ожидается {expected_total},"
             f" получено {current_total}")


def test_put_name_negative():
    """Тест проверяет поиск фильма с методом put."""
    with allure.step("название фильма для поиска"):
        text_name_film = "Тайна Коко"
    with allure.step("кодирование названия для api запроса"):
        encoded_text = quote(text_name_film)
    with allure.step("поиск фильма по названию с методом put"):
        resp = requests.put(f"{base_url}/search?query={encoded_text}",
                            headers=headers)
    with allure.step("Проверка статус кода с ожидаемым"):
        assert resp.status_code == 404, (f"Ожидался статус код 404,"
                                         f" получен {resp.status_code}")
