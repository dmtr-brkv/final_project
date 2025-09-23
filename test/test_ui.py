import allure
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@allure.title("Тестирование кинопоиска")
@allure.description("Тесты проверяет работу переходов"
                    " по вкладкам в разделе фильмы")
@allure.feature("кинопоиск")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.maximize_window()
    driver.get("https://www.kinopoisk.ru/")
    yield driver
    driver.quit()


def test_films(driver):
    """
        Тест проверяет переход на вкладку фильмы с главной страницы сайта.
    """
    with allure.step("время поиска локатора"):
        wait = WebDriverWait(driver, 15)
    with allure.step("нажимает на вкладку фильмы на главной страницы сайта"):
        films = wait.until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, "[data-tid='f76ee5ab']")
            )
        )
        films[2].click()
    with allure.step("получаем текущий URL страницы"):
        current_url_films = driver.current_url
    with (allure.step("ожидаемый URL")):
        expected_url_films = (
            'https://www.kinopoisk.ru/lists/categories/movies/1/'
        )
    with allure.step("Проверка результата с ожидаемым"):
        assert current_url_films == expected_url_films, \
            (f"Страница не совпадает: ожидается {expected_url_films},"
             f" получено {current_url_films}")


def test_films_expected(driver):
    """
        Тест проверяет переход на вкладку ожидаемые из вкладки фильмы.
    """
    with allure.step("время поиска локатора"):
        wait = WebDriverWait(driver, 15)
    with allure.step("нажимает на вкладку фильмы на главной страницы сайта"):
        films = wait.until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, "[data-tid='f76ee5ab']")
            )
        )
        films[2].click()
    with allure.step("нажимает на вкладку ожидаемые из вкладки фильмы"):
        button_lists = wait.until(EC.presence_of_all_elements_located
                                  ((By.CSS_SELECTOR, "[data-tid='7fb5f38d']")))
        button_lists[0].click()
    with allure.step("получаем текущий URL страницы"):
        current_url_films_expected = driver.current_url
    with (allure.step("ожидаемый URL")):
        expected_url_films_expected = (
            'https://www.kinopoisk.ru/lists/movies/planned-to-watch-films/'
        )
    with allure.step("Проверка результата с ожидаемым"):
        assert current_url_films_expected == expected_url_films_expected, \
            (f"Страница не совпадает: ожидается {expected_url_films_expected},"
             f" получено {current_url_films_expected}")
    driver.back()


def test_films_calendar(driver):
    """
        Тест проверяет переход на вкладку календарь из вкладки фильмы.
    """
    with allure.step("время поиска локатора"):
        wait = WebDriverWait(driver, 15)
    with allure.step("нажимает на вкладку фильмы на главной страницы сайта"):
        films = wait.until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, "[data-tid='f76ee5ab']")
            )
        )
        films[2].click()
    with allure.step("нажимает на вкладку календарь  из вкладки фильмы"):
        button_lists = wait.until(EC.presence_of_all_elements_located
                                  ((By.CSS_SELECTOR, "[data-tid='7fb5f38d']")))
        button_lists[1].click()
    with allure.step("получаем текущий URL страницы"):
        current_url_films_calendar = driver.current_url
    with allure.step("ожидаемый URL"):
        expected_url_films_calendar = 'https://www.kinopoisk.ru/premiere/'
    with allure.step("Проверка результата с ожидаемым"):
        assert current_url_films_calendar == expected_url_films_calendar, \
            (f"Страница не совпадает: ожидается {expected_url_films_calendar},"
             f" получено {current_url_films_calendar}")
    driver.back()


def test_films_box_office(driver):
    """
        Тест проверяет переход на вкладку бокс-офис из вкладки фильмы.
    """
    with allure.step("время поиска локатора"):
        wait = WebDriverWait(driver, 15)
    with allure.step("нажимает на вкладку фильмы на главной страницы сайта"):
        films = wait.until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, "[data-tid='f76ee5ab']")
            )
        )
        films[2].click()
    with allure.step("нажимает на вкладку календарь  из вкладки фильмы"):
        button_lists = wait.until(EC.presence_of_all_elements_located
                                  ((By.CSS_SELECTOR, "[data-tid='7fb5f38d']")))
        button_lists[2].click()
    with allure.step("получаем текущий URL страницы"):
        current_url_films_box_office = driver.current_url
    with allure.step("ожидаемый URL"):
        expected_url_films_box_office = 'https://www.kinopoisk.ru/box/'
    with allure.step("Проверка результата с ожидаемым"):
        assert current_url_films_box_office == expected_url_films_box_office, (
            f"Страница не совпадает: ожидается{expected_url_films_box_office},"
            f"получено {current_url_films_box_office}"
        )
    driver.back()


def test_films_awards(driver):
    """
        Тест проверяет переход на вкладку награды из вкладки фильмы.
    """
    with allure.step("время поиска локатора"):
        wait = WebDriverWait(driver, 15)
    with allure.step("нажимает на вкладку фильмы на главной страницы сайта"):
        films = wait.until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, "[data-tid='f76ee5ab']")
            )
        )
        films[2].click()
    with allure.step("нажимает на вкладку календарь  из вкладки фильмы"):
        button_lists = wait.until(EC.presence_of_all_elements_located
                                  ((By.CSS_SELECTOR, "[data-tid='7fb5f38d']")))
        button_lists[4].click()
    with allure.step("получаем текущий URL страницы"):
        current_url_films_awards = driver.current_url
    with allure.step("ожидаемый URL"):
        expected_url_films_awards = 'https://www.kinopoisk.ru/awards/'
    with allure.step("Проверка результата с ожидаемым"):
        assert current_url_films_awards == expected_url_films_awards, \
            (f"Страница не совпадает: ожидается {expected_url_films_awards},"
             f" получено {current_url_films_awards}")
    driver.back()
