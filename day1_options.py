import os


from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def build_driver(headless: bool = False) -> webdriver.Chrome:
    options = Options()
    options.add_argument("--incognito")
    options.add_argument("--window-size=1920x1080")

    if headless:
        options.add_argument("--headless=new") # Modern Headless mode
    else:
        options.add_argument("--start-maximized") # Visible UI mode

    return webdriver.Chrome(options=options)

if __name__ == "__main__":
    headless_mode = os.getenv("HEADLESS", "False").lower() == "true"
    driver = build_driver(headless=headless_mode)
    try:
        driver.get("https://www.python.org/")
        print("Title:", driver.title)
    finally:
        driver.quit()