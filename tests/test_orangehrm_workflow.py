import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.options import Options
from pages.login_page1 import LoginPage1
from pages.dashboard_page1 import DashboardPage1
from pages.pim_page1 import PIMPage1
from utils.config import config1
import time

@pytest.fixture
def driver():
    options = Options()
    # options.add_argument("--headless")  # Uncomment for headless
    service = Service(GeckoDriverManager().install())
    driver = webdriver.Firefox(service=service, options=options)
    driver.maximize_window()
    yield driver
    driver.quit()

def test_orangehrm_workflow(driver):
    driver.get(config1.BASE_URL)

    # Login
    login = LoginPage1(driver)
    login.login(config1.USERNAME, config1.PASSWORD)

    # Go to PIM
    dashboard = DashboardPage1(driver)
    dashboard.go_to_pim()

    # Add Employees
    pim = PIMPage1(driver)
    employees = [
        ("Peter", "Parker"),
        ("Tony", "Stark"),
        ("Steve", "Rogers"),
        ("Natasha", "Romanoff"),
    ]
    for fname, lname in employees:
        pim.add_employee(fname, lname)
        time.sleep(2)  # ensure employee added

    # Verify Employees
    pim.go_to_employee_list()
    time.sleep(3)
    for fname, lname in employees:
        full_name = f"{fname} {lname}"
        assert pim.is_employee_present(full_name)

    # Logout
    dashboard.logout()
