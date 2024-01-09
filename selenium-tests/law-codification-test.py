from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
import time
import utils as u
import os

def send_question_in_law_review(driver):
    u.switch_to_task_window(driver)

    button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Add LawQuestion")]')))
    button.click()

    input_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbInput1-input')))
    input_field.send_keys('Your text here')

    checkbox = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, 'pbCheckbox0-input')))
    checkbox.click()

    # Find the button using its text and click it
    button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Submit")]')))
    button.click()

def answer_to_questions_and_send_answers(driver):
    u.assing_all_tasks_to_user(driver)

    driver.refresh()

    u.switch_to_task_window(driver)

    input_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbInput0-input')))
    input_field.send_keys('Your text here')

    checkbox = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, 'pbCheckbox0-input')))
    checkbox.click()

    button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Submit")]')))
    button.click()

def approve_answers_to_questions(driver):
    u.switch_to_task_window(driver)

    button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Submit")]')))
    button.click()


# Open the browser and go to the login page
driver = webdriver.Firefox()

driver.maximize_window()

u.standard_begining(driver)

driver.refresh()

send_question_in_law_review(driver)

u.logout(driver)

u.login(driver, '21', '1')

answer_to_questions_and_send_answers(driver)

u.logout(driver)

u.login(driver, '11', '1')

approve_answers_to_questions(driver)

# Pause the execution for 5 seconds
time.sleep(5)
driver.close()
