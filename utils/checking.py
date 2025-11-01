class Checking:

    # Проверка заголовка страницы
    @staticmethod
    def check_title(driver):
        expected_title = "Swag Labs"
        assert expected_title in driver.title, \
            f"Проверка заголовка: Ошибка загрузки страницы. Ожидался заголовок '{expected_title}', получен '{driver.title}'"
        print(f"Проверка заголовка: Страница загружена успешно. Заголовок: '{driver.title}'")

    # Проверка текущего URL-адреса
    @staticmethod
    def check_url(driver, base_url):
        assert driver.current_url == base_url, \
            f"Проверка URL: URL-адрес не совпадает. Ожидался '{base_url}', получен '{driver.current_url}'"
        print(f"Проверка URL: URL-адрес совпадает с ожидаемым: '{driver.current_url}'")



