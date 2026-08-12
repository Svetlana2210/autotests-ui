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
#time.sleep(10)
print("Input Login")
password = driver.find_element(By.XPATH, "//input[@id='password']")
password.send_keys(password_all)
#time.sleep(10)
print("Input password")
button_login = driver.find_element(By.XPATH, "//input[@id='login-button']")
button_login.click()
#time.sleep(10)
print("Click Login Button")
text_products = driver.find_element(By.XPATH, "//span[@class='title']")
value_text_products = text_products.text
print(value_text_products)
assert value_text_products == "Products" #оператор сравнения
print("GOOD")