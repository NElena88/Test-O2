import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture
def driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()


def test_wikipedia_atmosphere_has_expected_oxygen_content(driver):
    wait = WebDriverWait(driver, 20)
    result = "Не пройдено"

    try:
        # 1. Открыть главную страницу Wikipedia
        driver.get("https://ru.wikipedia.org")

        # 2. В поле поиска ввести слово "Земля" и нажать Enter
        search_input = wait.until(
            EC.presence_of_element_located((By.NAME, "search"))
        )
        search_input.clear()
        search_input.send_keys("Земля")
        search_input.send_keys(Keys.ENTER)

        # 3. Дождаться появления списка статей после ввода в поле поиск слова 'Земля'
        # Ожидаем появления результатов поиска
        search_results = wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "mw-search-results"))
        )
        
        # Дополнительное ожидание, чтобы убедиться, что результаты полностью загружены
        wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".mw-search-result-heading a, .mw-search-results a"))
        )
        time.sleep(1)  # Небольшая задержка для полной загрузки результатов
        
        # Открыть ссылку верхней статьи под названием "Земля"
        # Ищем первую ссылку с названием "Земля" в результатах поиска
        first_result_link = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//div[@class='mw-search-result-heading']/a[@title='Земля'] | //ul[@class='mw-search-results']//a[@title='Земля'] | //div[contains(@class, 'mw-search-result')]//a[@title='Земля']")
            )
        )
        first_result_link.click()

        # 4. Дождаться появления заголовка "Земля"
        wait.until(EC.title_contains("Земля"))
        # Дополнительная проверка - ждем загрузки основного контента
        wait.until(EC.presence_of_element_located((By.ID, "mw-content-text")))
        
        # Проверяем наличие заголовка "Земля" на странице
        wait.until(
            EC.presence_of_element_located((By.XPATH, "//h1[@id='firstHeading']//span[contains(text(), 'Земля')] | //h1[contains(text(), 'Земля')]"))
        )

        # 5. Проскроллить вниз до заголовка "Химический состав атмосферы"
        HEADER_ATMO = (By.ID, "Химический_состав_атмосферы")
        section_heading = wait.until(EC.presence_of_element_located(HEADER_ATMO))
        # Скроллим к разделу
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", section_heading)
        time.sleep(1)  # Задержка после скролла для полной загрузки контента
        wait.until(EC.visibility_of(section_heading))

        # 6. Проверить, что в тексте первого параграфа указано содержание кислорода примерно 20,95%
        PARAGRAPH_ATMO = (By.XPATH, "//h4[@id='Химический_состав_атмосферы']/following::p[1]")
        paragraph = wait.until(EC.presence_of_element_located(PARAGRAPH_ATMO))
        paragraph_text = paragraph.text

        # 7. Если число найдено, тест считается пройденным, иначе — нет
        # Проверяем наличие 20,95% или 20.95% в тексте (учитываем разные форматы записи)
        oxygen_found = False
        if "20,95%" in paragraph_text or "20.95%" in paragraph_text:
            oxygen_found = True
        # Также проверяем альтернативные форматы записи (например, "около 21%", "~21%", "21 %")
        elif "20,9" in paragraph_text.replace(" ", "") or "20.9" in paragraph_text.replace(" ", ""):
            oxygen_found = True
        
        if oxygen_found:
            result = "Пройдено"
        else:
            result = "Не пройдено"
            pytest.fail(f"Ожидаемое содержание кислорода (20,95%) не найдено в тексте первого параграфа раздела. Текст параграфа: {paragraph_text[:200]}...")

    except Exception as e:
        result = "Не пройдено"
        print(f"Ошибка: {str(e)}")
        raise
    finally:
        # 10. В конце вывести результат теста: "Пройдено" или "Не пройдено"
        print("\n" + "="*50)
        print(f"РЕЗУЛЬТАТ ТЕСТА: {result}")
        print("="*50)


def test_wikipedia_atmosphere_does_not_have_incorrect_oxygen_content(driver):
    wait = WebDriverWait(driver, 20)
    result = "Не пройдено"

    try:
        # 1. Открыть главную страницу Wikipedia
        driver.get("https://ru.wikipedia.org")

        # 2. В поле поиска ввести слово "Земля" и нажать Enter
        search_input = wait.until(
            EC.presence_of_element_located((By.NAME, "search"))
        )
        search_input.clear()
        search_input.send_keys("Земля")
        search_input.send_keys(Keys.ENTER)

        # 3. Дождаться появления списка статей после ввода в поле поиск слова 'Земля'
        # Ожидаем появления результатов поиска
        search_results = wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "mw-search-results"))
        )
        
        # Дополнительное ожидание, чтобы убедиться, что результаты полностью загружены
        wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".mw-search-result-heading a, .mw-search-results a"))
        )
        time.sleep(1)  # Небольшая задержка для полной загрузки результатов
        
        # Открыть ссылку верхней статьи под названием "Земля"
        # Ищем первую ссылку с названием "Земля" в результатах поиска
        first_result_link = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//div[@class='mw-search-result-heading']/a[@title='Земля'] | //ul[@class='mw-search-results']//a[@title='Земля'] | //div[contains(@class, 'mw-search-result')]//a[@title='Земля']")
            )
        )
        first_result_link.click()

        # 4. Дождаться появления заголовка "Земля"
        wait.until(EC.title_contains("Земля"))
        # Дополнительная проверка - ждем загрузки основного контента
        wait.until(EC.presence_of_element_located((By.ID, "mw-content-text")))
        
        # Проверяем наличие заголовка "Земля" на странице
        wait.until(
            EC.presence_of_element_located((By.XPATH, "//h1[@id='firstHeading']//span[contains(text(), 'Земля')] | //h1[contains(text(), 'Земля')]"))
        )

        # 5. Проскроллить вниз до заголовка "Химический состав атмосферы"
        HEADER_ATMO = (By.ID, "Химический_состав_атмосферы")
        section_heading = wait.until(EC.presence_of_element_located(HEADER_ATMO))
        # Скроллим к разделу
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", section_heading)
        time.sleep(1)  # Задержка после скролла для полной загрузки контента
        wait.until(EC.visibility_of(section_heading))

        # 6. Проверить, что в тексте первого параграфа не указано значение "50%" для содержания кислорода
        PARAGRAPH_ATMO = (By.XPATH, "//h4[@id='Химический_состав_атмосферы']/following::p[1]")
        paragraph = wait.until(EC.presence_of_element_located(PARAGRAPH_ATMO))
        paragraph_text = paragraph.text

        # 7. Если число "50%" найдено, тест считается не пройденным, иначе — тест пройден
        # Проверяем отсутствие "50%" в тексте
        incorrect_value_found = False
        if "50%" in paragraph_text:
            incorrect_value_found = True
        
        if not incorrect_value_found:
            result = "Пройдено"
        else:
            result = "Не пройдено"
            pytest.fail(f"Неверное значение содержания кислорода (50%) найдено в тексте первого параграфа раздела. Текст параграфа: {paragraph_text[:200]}...")

    except Exception as e:
        result = "Не пройдено"
        print(f"Ошибка: {str(e)}")
        raise
    finally:
        # В конце вывести результат теста: "Пройдено" или "Не пройдено"
        print("\n" + "="*50)
        print(f"РЕЗУЛЬТАТ ТЕСТА: {result}")
        print("="*50)

