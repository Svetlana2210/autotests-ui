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
print("Input Login")
password = driver.find_element(By.XPATH, "//input[@id='password']")
password.send_keys(password_all)
print("Input password")
button_login = driver.find_element(By.XPATH, "//input[@id='login-button']")
button_login.click()
print("Click Login Button")
text_products = driver.find_element(By.XPATH, "//span[@class='title']")
value_text_products = text_products.text
print(value_text_products)

# INFO Product #1
product_1 = driver.find_element(By.XPATH, "//a[@id='item_4_title_link']")
value_product_1 = product_1.text
print(value_product_1)

price_product_1 = driver.find_element(By.XPATH, "//div[@class='inventory_item_price']")
value_product_1 = price_product_1.text
print(value_product_1)

cart = driver.find_element(By.XPATH, "//*[@id='shopping_cart_container']")
cart.click()
print('Enter Cart')

# INFO Cart Product 1

cart_product_1 = driver.find_element(By.XPATH, "//*[@id='item_4_title_link']")
value_cart_product_1 = product_1.text
print(value_product_1)

price_product_1 = driver.find_element(By.XPATH, "//*[@id='cart_contents_container'][1]")
value_cart_price_product_1 = price_product_1.text
print(value_product_1)
