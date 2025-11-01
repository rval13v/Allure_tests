from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager


class SauceCheck:

    base_url = 'https://www.saucedemo.com/'

    @staticmethod
    def open_browser():
        options = webdriver.ChromeOptions()
        options.add_experimental_option("detach", True)
        # options.add_argument("--headless")

        driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)
        driver.get(SauceCheck.base_url)
        driver.set_window_size(1920, 1080)

        return driver


