# 1.6

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import math
# import time

# # запуск браузера
# browser = webdriver.Chrome(executable_path="C:/chromedriver-win64/chromedriver.exe")

# try:
#     # открыть страницу
#     browser.get("http://suninjuly.github.io/find_link_text")

#     # вычисляем текст ссылки
#     link_text = str(math.ceil(math.pow(math.pi, math.e) * 10000))

#     # ищем ссылку и кликаем
#     link = browser.find_element(By.LINK_TEXT, link_text)
#     link.click()

#     # заполняем форму
#     input1 = browser.find_element(By.NAME, "first_name")
#     input1.send_keys("Ivan")

#     input2 = browser.find_element(By.NAME, "last_name")
#     input2.send_keys("Petrov")

#     input3 = browser.find_element(By.CLASS_NAME, "city")
#     input3.send_keys("Moscow")

#     input4 = browser.find_element(By.ID, "country")
#     input4.send_keys("Russia")

#     # отправка формы
#     button = browser.find_element(By.CSS_SELECTOR, "button.btn")
#     button.click()

# finally:
#     time.sleep(10)
#     browser.quit()



# from selenium import webdriver

# browser = webdriver.Chrome(executable_path="C:/chromedriver-win64/chromedriver.exe")
# browser.get("http://suninjuly.github.io/huge_form.html")
# elements = browser.find_elements_by_tag_name("input")
# for element in elements:
#     element.send_keys("Мой ответ")

# button = browser.find_element_by_css_selector("button.btn")
# button.click()

# alert = browser.switch_to.alert
# print(alert.text.split()[-1])
# alert.accept()

# browser.close()
# browser.quit()



# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time

# try:
#     browser = webdriver.Chrome(executable_path="C:/chromedriver-win64/chromedriver.exe")
#     browser.get("http://suninjuly.github.io/find_xpath_form")

#     browser.find_element(By.NAME, "first_name").send_keys("Ivan")
#     browser.find_element(By.NAME, "last_name").send_keys("Petrov")
#     browser.find_element(By.CLASS_NAME, "city").send_keys("Moscow")
#     browser.find_element(By.ID, "country").send_keys("Russia")

#     button = browser.find_element(By.XPATH, '//button[text()="Submit"]')
#     button.click()

# finally:
#     time.sleep(30)
#     browser.quit()



# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time

# try:
#     browser = webdriver.Chrome(executable_path="C:/chromedriver-win64/chromedriver.exe")
#     browser.get("http://suninjuly.github.io/registration1.html")

#     input1 = browser.find_element(By.CSS_SELECTOR, ".first_block .first")
#     input1.send_keys("Ivan")

#     input2 = browser.find_element(By.CSS_SELECTOR, ".first_block .second")
#     input2.send_keys("Petrov")

#     input3 = browser.find_element(By.CSS_SELECTOR, ".first_block .third")
#     input3.send_keys("ivan@test.com")

#     button = browser.find_element(By.CSS_SELECTOR, "button.btn")
#     button.click()

#     time.sleep(1)

#     welcome_text = browser.find_element(By.TAG_NAME, "h1").text
#     assert "Congratulations! You have successfully registered!" == welcome_text

# finally:
#     time.sleep(10)
#     browser.quit()



# 2

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time
# import math

# def calc(x):
#     return str(math.log(abs(12 * math.sin(int(x)))))

# try:
#     browser = webdriver.Chrome(executable_path="C:/chromedriver-win64/chromedriver.exe")
#     browser.get("https://suninjuly.github.io/math.html")

#     # получаем значение x
#     x_element = browser.find_element(By.ID, "input_value")
#     x = x_element.text
#     y = calc(x)

#     # вводим ответ
#     answer = browser.find_element(By.ID, "answer")
#     answer.send_keys(y)

#     # отмечаем checkbox
#     checkbox = browser.find_element(By.ID, "robotCheckbox")
#     checkbox.click()

#     # выбираем radiobutton
#     radiobutton = browser.find_element(By.ID, "robotsRule")
#     radiobutton.click()

#     # нажимаем Submit
#     button = browser.find_element(By.CSS_SELECTOR, "button.btn")
#     button.click()

# finally:
#     time.sleep(10)
#     browser.quit()



# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time
# import math

# def calc(x):
#     return str(math.log(abs(12 * math.sin(int(x)))))

# try:
#     browser = webdriver.Chrome(executable_path="C:/chromedriver-win64/chromedriver.exe")
#     browser.get("http://suninjuly.github.io/get_attribute.html")

#     # находим сундук
#     chest = browser.find_element(By.ID, "treasure")

#     # получаем значение атрибута valuex
#     x = chest.get_attribute("valuex")

#     # считаем функцию
#     y = calc(x)

#     # вводим ответ
#     answer = browser.find_element(By.ID, "answer")
#     answer.send_keys(y)

#     # отмечаем checkbox
#     browser.find_element(By.ID, "robotCheckbox").click()

#     # выбираем radiobutton
#     browser.find_element(By.ID, "robotsRule").click()

#     # нажимаем Submit
#     browser.find_element(By.CSS_SELECTOR, "button.btn").click()

# finally:
#     time.sleep(10)
#     browser.quit()



# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import Select
# import time

# try:
#     browser = webdriver.Chrome(executable_path="C:/chromedriver-win64/chromedriver.exe")
#     browser.get("https://suninjuly.github.io/selects1.html")

#     num1 = int(browser.find_element(By.ID, "num1").text)
#     num2 = int(browser.find_element(By.ID, "num2").text)

#     total = num1 + num2

#     select = Select(browser.find_element(By.TAG_NAME, "select"))
#     select.select_by_value(str(total))

#     browser.find_element(By.CSS_SELECTOR, "button.btn").click()

# finally:
#     time.sleep(10)
#     browser.quit()



# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import math
# import time

# def calc(x):
#     return str(math.log(abs(12 * math.sin(int(x)))))

# try:
#     browser = webdriver.Chrome(executable_path="C:/chromedriver-win64/chromedriver.exe")
#     browser.get("https://SunInJuly.github.io/execute_script.html")

#     x_element = browser.find_element(By.ID, "input_value")
#     x = x_element.text
#     y = calc(x)

#     browser.execute_script("window.scrollBy(0, 100);")

#     answer = browser.find_element(By.ID, "answer")
#     answer.send_keys(y)

#     checkbox = browser.find_element(By.ID, "robotCheckbox")
#     checkbox.click()

#     radiobutton = browser.find_element(By.ID, "robotsRule")
#     radiobutton.click()

#     button = browser.find_element(By.CSS_SELECTOR, "button.btn")
#     browser.execute_script("return arguments[0].scrollIntoView(true);", button)
#     button.click()

# finally:
#     time.sleep(10)
#     browser.quit()



# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time
# import os

# try:
#     browser = webdriver.Chrome(executable_path="C:/chromedriver-win64/chromedriver.exe")
#     browser.get("http://suninjuly.github.io/file_input.html")

#     browser.find_element(By.NAME, "firstname").send_keys("Ivan")
#     browser.find_element(By.NAME, "lastname").send_keys("Petrov")
#     browser.find_element(By.NAME, "email").send_keys("ivan@test.com")

#     current_dir = os.path.abspath(os.path.dirname(__file__))
#     file_path = os.path.join(current_dir, "file.txt")
#     browser.find_element(By.ID, "file").send_keys(file_path)

#     browser.find_element(By.CSS_SELECTOR, "button.btn").click()

# finally:
#     time.sleep(10)
#     browser.quit()



# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import math
# import time

# def calc(x):
#     return str(math.log(abs(12 * math.sin(int(x)))))

# try:
#     browser = webdriver.Chrome(executable_path="C:/chromedriver-win64/chromedriver.exe")
#     browser.get("http://suninjuly.github.io/alert_accept.html")

#     browser.find_element(By.CSS_SELECTOR, "button.btn").click()

#     alert = browser.switch_to.alert
#     alert.accept()

#     x_element = browser.find_element(By.ID, "input_value")
#     x = x_element.text
#     y = calc(x)

#     browser.find_element(By.ID, "answer").send_keys(y)
#     browser.find_element(By.CSS_SELECTOR, "button.btn").click()

# finally:
#     time.sleep(10)
#     browser.quit()



# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import math
# import time

# def calc(x):
#     return str(math.log(abs(12 * math.sin(int(x)))))

# try:
#     browser = webdriver.Chrome(executable_path="C:/chromedriver-win64/chromedriver.exe")
#     browser.get("http://suninjuly.github.io/redirect_accept.html")

#     browser.find_element(By.CSS_SELECTOR, "button.btn").click()

#     new_window = browser.window_handles[1]
#     browser.switch_to.window(new_window)

#     x_element = browser.find_element(By.ID, "input_value")
#     x = x_element.text
#     y = calc(x)

#     browser.find_element(By.ID, "answer").send_keys(y)
#     browser.find_element(By.CSS_SELECTOR, "button.btn").click()

# finally:
#     time.sleep(10)
#     browser.quit()



# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import math
# import time

# def calc(x):
#     return str(math.log(abs(12 * math.sin(int(x)))))

# try:
#     browser = webdriver.Chrome(executable_path="C:/chromedriver-win64/chromedriver.exe")
#     browser.get("http://suninjuly.github.io/explicit_wait2.html")

#     price = WebDriverWait(browser, 15).until(
#         EC.text_to_be_present_in_element((By.ID, "price"), "$100")
#     )

#     browser.find_element(By.ID, "book").click()

#     x_element = browser.find_element(By.ID, "input_value")
#     x = x_element.text
#     y = calc(x)

#     browser.find_element(By.ID, "answer").send_keys(y)
#     browser.find_element(By.ID, "solve").click()

# finally:
#     time.sleep(10)
#     browser.quit()



#3

# import unittest
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time

# class TestRegistration(unittest.TestCase):

#     def test_registration1(self):
#         browser = webdriver.Chrome(executable_path="C:/chromedriver-win64/chromedriver.exe")
#         browser.get("http://suninjuly.github.io/registration1.html")

#         input1 = browser.find_element(By.CSS_SELECTOR, ".first_block .first")
#         input1.send_keys("Ivan")
#         input2 = browser.find_element(By.CSS_SELECTOR, ".first_block .second")
#         input2.send_keys("Petrov")
#         input3 = browser.find_element(By.CSS_SELECTOR, ".first_block .third")
#         input3.send_keys("ivan@test.com")

#         button = browser.find_element(By.CSS_SELECTOR, "button.btn")
#         button.click()

#         time.sleep(1)
#         welcome_text = browser.find_element(By.TAG_NAME, "h1").text
#         self.assertEqual("Congratulations! You have successfully registered!", welcome_text)

#         browser.quit()

#     def test_registration2(self):
#         browser = webdriver.Chrome(executable_path="C:/chromedriver-win64/chromedriver.exe")
#         browser.get("http://suninjuly.github.io/registration2.html")

#         input1 = browser.find_element(By.CSS_SELECTOR, ".first_block .first")
#         input1.send_keys("Ivan")
#         input2 = browser.find_element(By.CSS_SELECTOR, ".first_block .second")
#         input2.send_keys("Petrov")
#         input3 = browser.find_element(By.CSS_SELECTOR, ".first_block .third")
#         input3.send_keys("ivan@test.com")

#         button = browser.find_element(By.CSS_SELECTOR, "button.btn")
#         button.click()

#         time.sleep(1)
#         welcome_text = browser.find_element(By.TAG_NAME, "h1").text
#         self.assertEqual("Congratulations! You have successfully registered!", welcome_text)

#         browser.quit()


# if __name__ == "__main__":
#     unittest.main()



# import pytest
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import time
# import math

# links = [
#     "https://stepik.org/lesson/236895/step/1",
#     "https://stepik.org/lesson/236896/step/1",
#     "https://stepik.org/lesson/236897/step/1",
#     "https://stepik.org/lesson/236898/step/1",
#     "https://stepik.org/lesson/236899/step/1",
#     "https://stepik.org/lesson/236903/step/1",
#     "https://stepik.org/lesson/236904/step/1",
#     "https://stepik.org/lesson/236905/step/1"
# ]

# @pytest.mark.parametrize('link', links)
# def test_stepik_feedback(link):
#     browser = webdriver.Chrome(executable_path="C:/chromedriver-win64/chromedriver.exe")
#     browser.get(link)

#     answer = math.log(int(time.time()))
#     textarea = WebDriverWait(browser, 5).until(
#         EC.presence_of_element_located((By.TAG_NAME, "textarea"))
#     )
#     textarea.clear()
#     textarea.send_keys(str(answer))

#     submit = browser.find_element(By.CSS_SELECTOR, "button.submit-submission")
#     submit.click()

#     feedback = WebDriverWait(browser, 5).until(
#         EC.presence_of_element_located((By.CLASS_NAME, "smart-hints__hint"))
#     )
#     text = feedback.text
#     assert text == "Correct!", f"Expected 'Correct!', got '{text}'"

#     browser.quit()



# import pytest


# @pytest.mark.xfail(strict=True)
# def test_succeed():
#     assert True


# @pytest.mark.xfail
# def test_not_succeed():
#     assert False


# @pytest.mark.skip
# def test_skipped():
#     assert False







#4

# from selenium.webdriver.common.by import By
# import math
# from pages.base_page import BasePage
# from pages.locators import ProductPageLocators
# from selenium.common.exceptions import NoAlertPresentException

# class ProductPage(BasePage):

#     def add_product_to_basket(self):
#         button = self.browser.find_element(*ProductPageLocators.ADD_TO_BASKET_BUTTON)
#         button.click()
#         self.solve_quiz_and_get_code()

#     def solve_quiz_and_get_code(self):
#         alert = self.browser.switch_to.alert
#         x = alert.text.split(" ")[2]
#         answer = str(math.log(abs(12 * math.sin(float(x)))))
#         alert.send_keys(answer)
#         alert.accept()
#         try:
#             alert = self.browser.switch_to.alert
#             alert_text = alert.text
#             print(f"Your code: {alert_text}")
#             alert.accept()
#         except NoAlertPresentException:
#             print("No second alert presented")

#     def should_be_message_about_adding(self):
#         product_name = self.browser.find_element(*ProductPageLocators.PRODUCT_NAME).text
#         message_name = self.browser.find_element(*ProductPageLocators.ADDED_MESSAGE).text
#         assert product_name == message_name, "Product name in the message is incorrect"

#     def should_be_message_basket_total(self):
#         product_price = self.browser.find_element(*ProductPageLocators.PRODUCT_PRICE).text
#         basket_total = self.browser.find_element(*ProductPageLocators.BASKET_TOTAL_MESSAGE).text
#         assert product_price == basket_total, "Basket total is incorrect"



# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time

# driver = webdriver.Chrome(executable_path="C:/chromedriver-win64/chromedriver.exe")
# driver.maximize_window()

# try:
#     driver.get("http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=newYear2019")
    
#     product_name_elem = driver.find_element(By.CSS_SELECTOR, ".product_main h1")
#     product_price_elem = driver.find_element(By.CSS_SELECTOR, ".product_main .price_color")
    
#     product_name = product_name_elem.text
#     product_price = product_price_elem.text
    
#     add_button = driver.find_element(By.CSS_SELECTOR, ".btn-add-to-basket")
#     add_button.click()
    
#     time.sleep(2)
    
#     success_message_elem = driver.find_element(By.CSS_SELECTOR, "#messages .alert-success .alertinner strong")
#     success_message_name = success_message_elem.text
    
#     assert success_message_name == product_name, f"Ожидалось название товара '{product_name}', но получили '{success_message_name}'"
    
#     basket_total_elem = driver.find_element(By.CSS_SELECTOR, ".basket-mini")
#     basket_total_text = basket_total_elem.text
    
#     assert product_price in basket_total_text, f"Ожидалось, что в корзине будет цена '{product_price}', но получили '{basket_total_text}'"
    
#     print("Тест пройден успешно! Название и цена товара совпадают с сообщением и корзиной.")

# finally:
#     driver.quit()