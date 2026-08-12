from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

options = webdriver.ChromeOptions() # возможность добавлять дополнительные настройки для браузера
options.add_experimental_option('detach', True) # опция, которая не позволит нашему браузеру закрыться
options.add_argument("--guest")#//или options.add_argument("--incognito") # опция, которая отключает оповещения от Браузера, с просьбой смены пароля
driver = webdriver.Chrome(options=options, service=ChromeService(ChromeDriverManager().install()))
base_url = 'https://www.saucedemo.com/'
driver.get(base_url)
driver.maximize_window()

# Вариант №2 запуска

# driver = webdriver.Chrome()
# driver.get('https://www.saucedemo.com/')
# driver.maximize_window()

# Вариант №3 запуска, с использованием Service

# options = webdriver.ChromeOptions()
# options.add_experimental_option("detach", True)
# options.add_argument("--guest") //или options.add_argument("--incognito")
# g = Service()
# driver = webdriver.Chrome(options=options, service=g)
# base_url = 'https://www.saucedemo.com/'
# driver.get(base_url)
# driver.maximize_window()