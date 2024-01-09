from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import utils as u
import os
import os

def logout(driver):
    # Switch back to the main content
    driver.switch_to.default_content()

    # Open sign out dialog
    button = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'button.btn.btn-link i.fa.fa-user-circle')))
    button.click()

    # Click the "Sign out" link
    link = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//a[contains(@href, "logoutservice?locale=en&redirect=true")]')))
    link.click()

def login(driver, username, password):
    # Find the login form by its ID
    login_form = driver.find_element(By.ID, 'LoginForm')

    # Find the username and password input fields by their IDs
    username_input = login_form.find_element(By.ID, 'username')
    password_input = login_form.find_element(By.ID, 'password')

    # Input text into the username and password fields
    username_input.send_keys(username)
    password_input.send_keys(password)

    # Submit the form (assuming the submit button has a type="submit" attribute)
    submit_button = login_form.find_element(By.CSS_SELECTOR, 'input[type="submit"]')
    submit_button.click()

    switch_to_change_application_frame_and_choose_application(driver, 'bonitaframe', 'a[href="http://localhost:8080/bonita/apps/userAppBonita/"]')

def switch_to_change_application_frame_and_choose_application(driver, iframe_id, element_css_selector):
    # Switch back to the main content
    driver.switch_to.default_content()

    # Switch to the iframe
    iframe = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, iframe_id)))
    driver.switch_to.frame(iframe)

    # Now you can find the element
    element = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, element_css_selector)))
    element.click()

def assing_all_tasks_to_user(driver):
    driver.switch_to.default_content()

    time.sleep(1)

    outer_iframe = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'bonitaframe')))
    driver.switch_to.frame(outer_iframe)

    # Find the checkbox using the CSS selector and click it
    checkbox = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'input[type="checkbox"][ng-checked="$allSelected"][ng-click="$toggleAll()"][bo-selectall]')))
    checkbox.click()

    # Find the button using its ID and click it
    button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, 'btn-group-assigntome')))
    button.click()

def switch_to_task_window(driver):
    driver.switch_to.default_content()

    time.sleep(1)

    outer_iframe = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'bonitaframe')))
    driver.switch_to.frame(outer_iframe)

    viewer_iframe = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, 'Viewer-frame')))
    driver.switch_to.frame(viewer_iframe)

def path_to_standard_file():
    return path_to_file('GBT.pdf')

def path_to_file(filename):
    dir_path = os.path.dirname(os.path.realpath(__file__))
    combined_path = os.path.join(dir_path, filename)
    return combined_path

def standard_begining(driver):
    driver.get("http://localhost:8080/bonita/login.jsp?_l=en&redirectUrl=apps%2FappDirectoryBonita")

    # Login
    login(driver, '21', '1')

    # Switch back to the main content
    driver.switch_to.default_content()

    # Start the law codification process
    element = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'a[href="../process-list/"]')))
    element.click()

    # Switch to the outer iframe
    outer_iframe = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'bonitaframe')))
    driver.switch_to.frame(outer_iframe)

    # Press the "Start" button
    element = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, '//tr[.//td[text()="Law Codification pool"]]//span[@class="glyphicon glyphicon-play"]')))
    element.click()

    # Switch to the inner iframe
    inner_iframe = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//iframe[starts-with(@src, "http://localhost:8080/bonita/portal/resource/process/Law Codification pool/1.0/content/")]')))
    driver.switch_to.frame(inner_iframe)

    # Fill the form and submit it
    addLawsForm = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'form[name="$form"]')))

    button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Add Law")]')))
    button.click()

    # Find the input field using its ID and type into it
    input_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbInput0-input')))
    input_field.send_keys('Your text here')

    dir_path = os.path.dirname(os.path.realpath(__file__))
    combined_path = os.path.join(dir_path, 'GBT.pdf')

    # Find the file upload input field using its ID and send the file path
    file_upload = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbUpload0-input-label')))
    file_upload.send_keys(combined_path)

    # Find the second file upload input field using its ID and send the file path
    file_upload = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbUpload1-input-label')))
    file_upload.send_keys(combined_path)

    submitButton = WebDriverWait(addLawsForm, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[text()="Submit"]')))
    submitButton.click()

    logout(driver)

    # Login
    login(driver, '11', '1')

    assing_all_tasks_to_user(driver)

    switch_to_task_window(driver)

    # Check the checkbox
    checkbox = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, 'pbCheckbox0-input')))
    checkbox.click()

    # Click the Submit button
    submitButton = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[text()="Submit"]')))
    submitButton.click()
