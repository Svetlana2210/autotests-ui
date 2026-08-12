from selenium.webdriver.common.action_chains import ActionChains    #импорт класс ActionChains
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.ie.service import Service
import time

service = Service(executable_path=r'C:\Users\user\Desktop\PythonProject\chromedriver.exe')
driver = webdriver.Chrome(service=service)
base_url = 'https://www.saucedemo.com/'
driver.get(base_url)
driver.maximize_window()

login = "standard_user"
password_all = "secret_sauce"

user_name = driver.find_element(By.XPATH, "//input[@id='user-name']")
user_name.send_keys(login)
password = driver.find_element(By.XPATH, "//input[@id='password']")
password.send_keys(password_all)
button_login = driver.find_element(By.XPATH, "//input[@id='login-button']")
button_login.click()
text_products = driver.find_element(By.XPATH, "//span[@class='title']")
value_text_products = text_products.text
time.sleep(5)

actions = ActionChains(driver)    #создание экземпляра класса для перемещения по окну браузера
element = driver.find_element(By.ID, 'item_2_title_link')    #поиск элемента на странице, с указанием локатора (для примера взят товар в самом низу страницы)
actions.move_to_element(element).perform()    #наведение на требуемые объект страницы, по локатору
time.sleep(5)
