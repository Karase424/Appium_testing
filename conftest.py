import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options

@pytest.fixture
def driver():
    # Настройки подключения
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "emulator-5554"
    options.app = r"C:\Users\Alina\Desktop\notes_appium\app\ColorNote Notepad Notes_4.8.4_APKPure.apk"
    options.automation_name = "UiAutomator2"
    
    # Дополнительные опции для стабильности
    options.new_command_timeout = 3600
    options.connect_hardware_keyboard = True
    
    # Запуск драйвера
    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    driver.implicitly_wait(10)
    
    yield driver
    
    driver.quit()  # Закрыть сессию после теста