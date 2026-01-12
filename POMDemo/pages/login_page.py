from selenium.webdriver.common.by import By


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_textbox = (By.ID, "uname")
        self.password_textbox = (By.ID, "pwd")
        self.login_button = (By.XPATH, "/html/body/div[3]/div[1]/fieldset/form/div/input[3]")

    def open_page(self, url):
        self.driver.get(url)


    def enter_username(self, username="test"):
        self.driver.find_element(*self.username_textbox).send_keys(username)
        # el * permite pasar la variable como tupple  equivalente -> find_element(By.ID, "username")

    def enter_password(self, password="test"):
        self.driver.find_element(*self.password_textbox).send_keys(password)

    def click_login_button(self):
        self.driver.find_element(*self.login_button).click()