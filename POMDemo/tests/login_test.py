import pytest
import time
from POMDemo.pages.login_page import LoginPage


@pytest.mark.parametrize("username ,password", [
    ("test", "test"),
    ("user2", "pass2"),
    ("user3", "pas3")
])

def test_login(driver, username, password):

    login_page = LoginPage(driver)
    login_page.open_page("https://trytestingthis.netlify.app/")

    time.sleep(2)

    login_page.enter_username("test")
    login_page.enter_password("test")

    time.sleep(5)

    login_page.click_login_button()

    time.sleep(2)

    assert "Successful" in driver.page_source

    print("Test Completed")