from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://www.python.org/")
driver.maximize_window()
driver.quit()
