import time
from appium.webdriver.common.appiumby import AppiumBy

class TestNotes:
    def test_create_note(self, driver):
        # тут просто принимаем политику приложения и разрешение отправлять уведомления
        next1_btn = driver.find_element(AppiumBy.ID, 'com.socialnmobile.dictapps.notepad.color.note:id/step1_next')
        next1_btn.click()

        time.sleep(2)

        next2_btn = driver.find_element(AppiumBy.ID, 'com.socialnmobile.dictapps.notepad.color.note:id/step3_next')
        next2_btn.click()

        time.sleep(1)

        permission_btn = driver.find_element(AppiumBy.ID, 'com.android.permissioncontroller:id/permission_allow_button')
        permission_btn.click()

        time.sleep(1)

        # входим в приложение окончательно
        skip_btn = driver.find_element(AppiumBy.ID, 'com.socialnmobile.dictapps.notepad.color.note:id/btn_start_skip')
        skip_btn.click()
        time.sleep(2)

        # Нажать кнопку создания
        create_btn = driver.find_element(AppiumBy.ID, 'com.socialnmobile.dictapps.notepad.color.note:id/bottom_fab')
        create_btn.click()

        # Выбор типа заметки
        choose_item_btn = driver.find_element(AppiumBy.XPATH, '//android.widget.ListView[@resource-id="com.socialnmobile.dictapps.notepad.color.note:id/select_dialog_listview"]/android.widget.LinearLayout[1]/android.widget.LinearLayout')
        choose_item_btn.click()
        
        # Ввести заголовок
        title_field = driver.find_element(AppiumBy.ID, 'com.socialnmobile.dictapps.notepad.color.note:id/edit_title')
        title_field.click()
        title_field.send_keys("Мой автотест")
        
        # Ввести текст
        body_field = driver.find_element(AppiumBy.ID, 'com.socialnmobile.dictapps.notepad.color.note:id/edit_note')
        body_field.click()
        body_field.send_keys("Это текст созданный роботом с помощью Python и Appium")
        
        # Сохранить
        save_button = driver.find_element(AppiumBy.ID, 'com.socialnmobile.dictapps.notepad.color.note:id/back_btn')
        save_button.click()
        
        time.sleep(2)

        # Выйти(здесь одна кнопка, просто она меняет вид)
        save_button.click()
        
        # Здесь проверка элемента в списке с текстом "Мой автотест"
        created_note = driver.find_element(AppiumBy.XPATH, '//android.widget.TextView[@resource-id="com.socialnmobile.dictapps.notepad.color.note:id/title"]')
        
        # если список не найден(на всякий случай)
        assert created_note.is_displayed(), "Заметка с заголовком 'Мой автотест' не найдена в списке!"
        
        print("Тест пройден успешно!")