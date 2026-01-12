import pytest
import time
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture()
def driver():
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.implicitly_wait(10)
    yield driver
    driver.close()
    driver.quit()

def test_google_test(driver):

    driver.get("https://www.google.com")
    # google_search_box = driver.find_element(
    #     By.XPATH, '//*[@part="searchbox-input"]')  // No funciono
    # google_search_box.clear()
    # google_search_box.send_keys("Automation")
    # google_search_box.send_keys(Keys.RETURN)
    time.sleep(2)
    print("Test Completed")