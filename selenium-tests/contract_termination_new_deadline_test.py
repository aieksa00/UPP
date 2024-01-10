from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import utils as u
import contract_termination_utils as ctu
from datetime import datetime, timedelta

def pick_new_date(driver: webdriver.Firefox):
    u.switch_to_task_window(driver)

    # Calculate the date that is 5 days from today
    date = datetime.now() + timedelta(days=5)
    date_str = date.strftime('%m/%d/%Y')

    # Send the date to the input element
    element = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbDatepicker0-input')))
    element.send_keys(date_str)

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

ctu.decide_course_of_action(driver, 'pbCheckbox2-input')

# Pasue for 2 seconds, then refresh the page
time.sleep(2)
driver.refresh()

u.assing_all_tasks_to_user(driver)

pick_new_date(driver)

# Pause the execution for 5 seconds
time.sleep(5)
driver.close()