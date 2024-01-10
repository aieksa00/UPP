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

def codify_law(driver, upload_new_file = True):
    u.switch_to_task_window(driver)

    if upload_new_file:
        button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Add File")]')))
        button.click()

    file_upload = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbUpload0-input-label')))
    file_upload.send_keys(u.path_to_standard_file())

    submit_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Submit")]')))
    submit_button.click()

def review_codified_law_and_leave_a_comment(driver):
    u.assing_all_tasks_to_user(driver)

    u.switch_to_task_window(driver)

    button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Add LawComment")]')))
    button.click()

    text_input = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbInput0-input')))
    text_input.send_keys('Your text here')

# Find the button using its text and click it
    submit_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Submit")]')))
    submit_button.click()

def approve_codified_law(driver):
    u.assing_all_tasks_to_user(driver)

    u.switch_to_task_window(driver)

    checkbox = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbCheckbox0-input')))
    checkbox.click()

    button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Submit")]')))
    button.click()

def send_to_government_to_review_codified_law(driver):
    u.switch_to_task_window(driver)

    checkbox = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbCheckbox0-input')))
    checkbox.click()

    button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Submit")]')))
    button.click()

def initial_review_of_laws_and_leave_a_comment(driver):
    u.assing_all_tasks_to_user(driver)

    u.switch_to_task_window(driver)

# Find the button using its text and click it
    button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Add LawComment")]')))
    button.click()

# Find the text input field and send the text
    text_input = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbInput0-input')))
    text_input.send_keys('Your text here')

# Find the button using its text and click it
    submit_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Submit")]')))
    submit_button.click()

def first_review_of_comments_and_change_of_laws(driver):
    u.switch_to_task_window(driver)

    file_upload = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbUpload0-input-label')))
    file_upload.send_keys(u.path_to_standard_file())

    checkbox = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbCheckbox0-input')))
    checkbox.click()

    checkbox = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbCheckbox1-input')))
    checkbox.click()

    submit_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Submit")]')))
    submit_button.click()

def review_changed_laws(driver):
    u.assing_all_tasks_to_user(driver)

    u.switch_to_task_window(driver)

    button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Add LawComment")]')))
    button.click()

    text_input = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbInput1-input')))
    text_input.send_keys('Your text here')

    submit_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Submit")]')))
    submit_button.click()


def fix_laws(driver):
    u.switch_to_task_window(driver)

    file_upload = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbUpload0-input-label')))
    file_upload.send_keys(u.path_to_standard_file())

    submit_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Submit")]')))
    submit_button.click()

def approve_fixed_law(driver):
    u.assing_all_tasks_to_user(driver)

    u.switch_to_task_window(driver)

    checkbox = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbCheckbox0-input')))
    checkbox.click()

    submit_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Submit")]')))
    submit_button.click()

def dismiss_law_reviewed_by_second_attorney(driver):
    u.assing_all_tasks_to_user(driver)

    u.switch_to_task_window(driver)

    button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Add LawComment")]')))
    button.click()

    text_input = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbInput2-input')))
    text_input.send_keys('Your text here')

    submit_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Submit")]')))
    submit_button.click()

def dismiss_law_send_to_gov_for_review(driver):
    u.switch_to_task_window(driver)

    button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Add LawComment")]')))
    button.click()

    text_input = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbInput3-input')))
    text_input.send_keys('Your text here')

    submit_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Submit")]')))
    submit_button.click()

def next_round_of_review(driver):
    u.switch_to_task_window(driver)

    file_upload = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbUpload0-input-label')))
    file_upload.send_keys(u.path_to_standard_file())

    checkbox = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbCheckbox1-input')))
    checkbox.click()

    submit_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Submit")]')))
    submit_button.click()

def approve_codifed_law_after_review(driver):
    u.assing_all_tasks_to_user(driver)

    u.switch_to_task_window(driver)

    checkbox = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbCheckbox0-input')))
    checkbox.click()

    submit_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Submit")]')))
    submit_button.click()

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

driver.refresh()

codify_law(driver)

driver.refresh()

review_codified_law_and_leave_a_comment(driver)

driver.refresh()

codify_law(driver, False)

driver.refresh()

approve_codified_law(driver)

driver.refresh()

send_to_government_to_review_codified_law(driver)

u.logout(driver)

u.login(driver, '21', '1')

initial_review_of_laws_and_leave_a_comment(driver)

u.logout(driver)

u.login(driver, '11', '1')

first_review_of_comments_and_change_of_laws(driver)

driver.refresh()

review_changed_laws(driver)

driver.refresh()

fix_laws(driver)

driver.refresh()

approve_fixed_law(driver)

u.logout(driver)

u.login(driver, '21', '1')

time.sleep(5)

dismiss_law_reviewed_by_second_attorney(driver)

driver.refresh()

dismiss_law_send_to_gov_for_review(driver)

u.logout(driver)

u.login(driver, '11', '1')

next_round_of_review(driver)

u.logout(driver)

u.login(driver, '21', '1')

approve_codifed_law_after_review(driver)


# Pause the execution for 5 seconds
time.sleep(5)
driver.close()
