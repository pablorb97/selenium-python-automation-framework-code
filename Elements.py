import time
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=ChromeService(executable_path=ChromeDriverManager().install()))

#driver.get('https://google.com')

#googleSearchBox = driver.find_element(By.ID, "input")
#googleSearchBox.send_keys('Automation')
#googleSearchBox.send_keys(Keys.RETURN)
# driver.find_element(By.ID, "composeButton").click()

driver.get('https://trytestingthis.netlify.app/')

driver.find_element(By.ID, 'fname').send_keys("Nombre")
driver.find_element(By.ID, 'lname').send_keys("Apellido")

time.sleep(2)

driver.find_element(By.XPATH, "/html/body/div[3]/div[2]/form/fieldset/button").click()
#driver.find_element(By.XPATH, "button[@class='btn btn-success']").click()

time.sleep(2)

driver.close()