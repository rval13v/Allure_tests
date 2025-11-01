from utils.api import SauceCheck
from utils.checking import Checking
import time


class TestBrowser:

    def test_open_browser_and_check(self):
        print('\nЗапуск теста открытия браузера ')
        # Открываем браузер и получаем объект driver
        driver_instance = SauceCheck.open_browser()

        # Выполняем проверки, передавая driver и URL
        Checking.check_title(driver_instance)
        Checking.check_url(driver_instance, SauceCheck.base_url)
        print("Все проверки пройдены успешно!")

        time.sleep(3)
        driver_instance.quit()
