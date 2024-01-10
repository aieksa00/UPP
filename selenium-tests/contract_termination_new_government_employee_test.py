from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import time
import utils as u
import contract_termination_utils as ctu

def select_new_government_employee(driver: webdriver.Firefox, employeeUsername: str):
    u.switch_to_task_window(driver)

    # Locate the dropdown menu
    dropdown = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.NAME, 'pbSelect0')))

    # Create a Select object
    select = Select(dropdown)

    # Select the option by visible text
    select.select_by_visible_text(employeeUsername)

    # Click the submit button
    submitButton = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[text()="Submit"]')))
    submitButton.click()


# Open the browser and go to the login page
driver = webdriver.Firefox()
driver.maximize_window()

u.standard_begining(driver)

ctu.standard_contract_termination_begining(driver, 'Continue Law Codification', 'Make a Change')

# Pasue for 2 seconds, then refresh the page
time.sleep(2)
driver.refresh()

ctu.decide_course_of_action(driver, 'pbCheckbox1-input')

u.logout(driver)

# Government prime minister
u.login(driver, '22', '2')
u.assing_all_tasks_to_user(driver)

select_new_government_employee(driver, '23')

# Pause the execution for 5 seconds
time.sleep(5)
driver.close()