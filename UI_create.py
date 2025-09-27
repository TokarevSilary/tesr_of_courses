from selenium.webdriver import Chrome, Keys, ChromeOptions
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import TimeoutException


def username_yandex(login):

    url = "https://passport.yandex.ru/auth/"

    chrome_path = ChromeDriverManager().install()
    service = Service(executable_path=chrome_path)
    browser = Chrome(service=service)

    browser.get(url)

    error = False
    try:
        login_user = WebDriverWait(browser, 5).until(
            EC.element_to_be_clickable((By.ID, "passp-field-login"))
        )
    except TimeoutException as e:
        error = True

    if not error:
        login_user = WebDriverWait(browser, 20).until(
            EC.element_to_be_clickable((By.ID, "passp-field-login"))
        )
        div_information = browser.find_elements(By.CSS_SELECTOR, "div.layout")
        for tags in div_information:
            # print(tags.text)
            elements_user = tags.find_element(By.CSS_SELECTOR, "div.layout_controls")
            # password_user.click()
            next_user = elements_user.find_element(
                By.CSS_SELECTOR, "div.passp-sign-in-button"
            )
            login_user_hh = browser.find_element(By.ID, "passp-field-login")
            login_user_hh.send_keys(login)
            next_user.click()
            error_user = WebDriverWait(browser, 120).until(
                EC.element_to_be_clickable((By.ID, "field:input-login:hint"))
            )
            return error_user.text
    else:
        login_user = WebDriverWait(browser, 120).until(
            EC.element_to_be_clickable((By.ID, "react-aria-6"))
        )
        div_information = browser.find_elements(By.CSS_SELECTOR, "div.layout-down")
        for tags in div_information:

            next_user = tags.find_element(
                By.CSS_SELECTOR, "button[data-testid='add-user-next']"
            )
            login_body = browser.find_element(By.CSS_SELECTOR, "div.body-auth")
            login_final = login_body.find_element(
                By.CSS_SELECTOR, "input[data-testid='text-field-input']"
            )
            login_final.send_keys(login)
            next_user.click()

            error_user = WebDriverWait(browser, 120).until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, "span[data-testid='error-message'] > span")
                )
            )

            return error_user.text
    return browser.quit()
