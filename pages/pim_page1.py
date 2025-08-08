from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage
import re

class PIMPage1(BasePage):
    # Locators
    ADD_BUTTON = (By.XPATH, "//button[text()=' Add ']")
    FIRSTNAME = (By.NAME, "firstName")
    LASTNAME = (By.NAME, "lastName")
    SAVE_BUTTON = (By.XPATH, "//button[@type='submit']")
    EMPLOYEE_LIST_MENU = (By.XPATH, "//a[text()='Employee List']")
    EMPLOYEE_SEARCH_FIELD = (By.XPATH, "//input[@placeholder='Type for hints...']")
    EMPLOYEE_TABLE_ROWS = (By.XPATH, "//div[@class='oxd-table-body']/div[@class='oxd-table-card']")
    LOADER = (By.CLASS_NAME, "oxd-form-loader")
    RECORDS_FOUND_LABEL = (By.XPATH, "//span[contains(text(), 'Records Found')]")
    NO_RECORDS_LABEL = (By.XPATH, "//span[contains(text(), 'No Records Found')]")

    def add_employee(self, fname, lname):
        """Adds one employee."""
        self.go_to_employee_list()
        self._wait_loader()

        # Click 'Add'
        self.click(self.ADD_BUTTON)
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.FIRSTNAME))
        self._wait_loader()

        # Fill form
        self.enter_text(self.FIRSTNAME, fname)
        self.enter_text(self.LASTNAME, lname)

        # Save
        self.click(self.SAVE_BUTTON)
        self._wait_loader()

        # Return to Employee List
        self.go_to_employee_list()
        self._wait_loader()

    def go_to_employee_list(self):
        """Navigates to Employee List page."""
        self.click(self.EMPLOYEE_LIST_MENU)
        self._wait_loader()

    def is_employee_present(self, full_name):
        """Searches employee by name and verifies using record count."""
        self.go_to_employee_list()
        self._wait_loader()

        # Search by name
        search_field = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.EMPLOYEE_SEARCH_FIELD)
        )
        search_field.clear()
        search_field.send_keys(full_name)

        # Click search button if present
        try:
            search_btn = self.driver.find_element(By.XPATH, "//button[@type='submit']")
            search_btn.click()
        except Exception as e:
            print("Search button not found or clickable:", e)

        self._wait_loader()

        # Try reading "Records Found" label
        num_records = 0
        try:
            records_elem = WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(self.RECORDS_FOUND_LABEL)
            )
            records_text = records_elem.text
            print("Records counter text:", records_text)
            match = re.search(r"Records Found:\s*(\d+)", records_text)
            num_records = int(match.group(1)) if match else 0
        except:
            # Try "No Records Found"
            try:
                no_records_elem = self.driver.find_element(*self.NO_RECORDS_LABEL)
                print("Records counter text:", no_records_elem.text)
                num_records = 0
            except:
                # Fallback: count the table rows
                rows = self.driver.find_elements(*self.EMPLOYEE_TABLE_ROWS)
                #print("Fallback row count:", len(rows))
                num_records = len(rows)

        if num_records >= 1:
            print(f"{full_name}: Name Verified (records found = {num_records})")
            return True
        else:
            print(f"{full_name}: Name NOT Found (records found = {num_records})")
            return False

    def _wait_loader(self):
        """Waits for loader overlay to disappear."""
        try:
            WebDriverWait(self.driver, 10).until(
                EC.invisibility_of_element_located(self.LOADER)
            )
        except:
            pass