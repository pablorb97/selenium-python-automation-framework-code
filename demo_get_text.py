import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

class DemoGetText:
    def __init__(self):
        self.driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
        self.driver.get("https://yatra.com")

    def demo_gettext(self):
        text = self.driver.find_element(
            By.XPATH, '//*[@id="HotelRecommendation"]/div/div[2]/a/div/div/div[1]/p[1]').text
        print(text)
        time.sleep(5)

findbyid = DemoGetText()
findbyid.demo_gettext()
