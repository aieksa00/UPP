from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import utils as u
import time


# Fill the form for contract termination
def fill_termination_form(driver: webdriver.Firefox):
    u.switch_to_task_window(driver)

    element = WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.ID, 'pbInput0-input')))
    element.send_keys('Not enough time to fisnish the task')

    element = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Submit")]')))
    element.click()

    driver.switch_to.default_content()

# Fill the form for review of contract termination
def fill_review_termination_form(driver: webdriver.Firefox, buttonText: str):
    u.assing_all_tasks_to_user(driver)
    driver.switch_to.default_content()

    u.switch_to_task_window(driver)

    element = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, f'//button[contains(text(), "{buttonText}")]')))
    element.click()

    driver.switch_to.default_content()

def decide_course_of_action(driver: webdriver.Firefox, checkboxId: str):
    # Assing all tasks to the user
    u.assing_all_tasks_to_user(driver)
    driver.switch_to.default_content()

    # Switch to the task window
    u.switch_to_task_window(driver)
    element = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, checkboxId)))
    element.click()

    submitButton = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[text()="Submit"]')))
    submitButton.click()


def standard_contract_termination_begining(driver: webdriver.Firefox, buttonTextGovernment: str, buttonTextAgency: str):
    # Wait for 5 seconds for tiemr to expier, and 2 more seconds just to be sure, then refresh the page
    time.sleep(7)
    driver.refresh()

    # Agency attorney
    fill_termination_form(driver)
    u.logout(driver)

    # Government employee
    u.login(driver, '21', '1')
    fill_termination_form(driver)
    u.logout(driver)

    # Government prime minister
    u.login(driver, '22', '2')
    fill_review_termination_form(driver, buttonTextGovernment)
    u.logout(driver)

    # Agency manager
    u.login(driver, '14', '1')
    fill_review_termination_form(driver, buttonTextAgency)