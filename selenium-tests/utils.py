from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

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

def switch_to_change_application_frame_and_choose_application(driver, iframe_id, element_css_selector):
    # Switch to the iframe
    iframe = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, iframe_id)))
    driver.switch_to.frame(iframe)

    # Now you can find the element
    element = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, element_css_selector)))
    element.click()

    # Switch back to the main content
    driver.switch_to.default_content()