from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

service = Service(executable_path=r'C:\Users\user\Desktop\PythonProject\chromedriver.exe')
driver = webdriver.Chrome(service=service)
driver.get('https://www.saucedemo.com/')
driver.maximize_window() # Открывает в максимальном окне
#username = driver.find_element(By.ID,'user-name') # По id
#username = driver.find_element(By.NAME,'user-name') #По name
#username = driver.find_element(By.XPATH,'//*[@id="user-name"]') # По full xpath
#username = driver.find_element(By.XPATH,"//input[@id='user-name']") # По id xpath
username = driver.find_element(By.XPATH,"//input[@id='user-name']")
username.send_keys("standard_user")
time.sleep(10)
driver.close()