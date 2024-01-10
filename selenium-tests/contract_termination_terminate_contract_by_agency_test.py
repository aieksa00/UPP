from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import utils as u
import contract_termination_utils as ctu
import os

def prepare_documents(driver: webdriver.Firefox):
    u.switch_to_task_window(driver)

    button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Add File")]')))
    button.click()

    dir_path = os.path.dirname(os.path.realpath(__file__))
    combined_path = os.path.join(dir_path, 'GBT.pdf')

    file_upload = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbUpload0-input-label')))
    file_upload.send_keys(combined_path)

    submitButton = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[text()="Submit"]')))
    submitButton.click()

# Open the browser and go to the login page
driver = webdriver.Firefox()
driver.maximize_window()

u.standard_begining(driver)

ctu.standard_contract_termination_begining(driver, 'Continue Law Codification', 'Make a Change')

# Pasue for 2 seconds, then refresh the page and assing all tasks to the user
time.sleep(2)
driver.refresh()

ctu.decide_course_of_action(driver, 'pbCheckbox3-input')

# Pasue for 2 seconds, then refresh the page
time.sleep(2)
driver.refresh()

u.assing_all_tasks_to_user(driver)

prepare_documents(driver)

# Pause the execution for 5 seconds
time.sleep(5)
driver.close()