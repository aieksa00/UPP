from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from utils import login, switch_to_change_application_frame_and_choose_application

# Open the browser and go to the login page
driver = webdriver.Firefox()
driver.get("http://localhost:8080/bonita/login.jsp?_l=en&redirectUrl=apps%2FappDirectoryBonita")

# Login
login(driver, '21', '1')

# Choose the application to work with
switch_to_change_application_frame_and_choose_application(driver, 'bonitaframe', 'a[href="http://localhost:8080/bonita/apps/userAppBonita/"]')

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
# Add logic for filling the form here
# ...
submitButton = WebDriverWait(addLawsForm, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[text()="Submit"]')))
submitButton.click()

# Switch to the outer iframe - this is needed because the outer iframe became stale
WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'bonitaframe')))
outer_iframe = driver.find_element(By.ID, 'bonitaframe')
driver.switch_to.frame(outer_iframe)

# Switch back to the main content
driver.switch_to.default_content()

# Open sign out dialog
button = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'button.btn.btn-link i.fa.fa-user-circle')))
button.click()

# Click the "Sign out" link
link = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//a[contains(@href, "logoutservice?locale=en&redirect=true")]')))
link.click()

# Login
login(driver, '11', '1')

# Choose the application to work with
switch_to_change_application_frame_and_choose_application(driver, 'bonitaframe', 'a[href="http://localhost:8080/bonita/apps/userAppBonita/"]')

# Start the law codification process
element = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'a[href="../task-list/"]')))
element.click()

# Switch to the iframe
iframe = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'bonitaframe')))
driver.switch_to.frame(iframe)

# Click the table row with the task
last_row = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '(//table[@class="table table-hover table-striped TaskTable"]//tr)[last()]')))
last_row.click()

# Click the Take task button
button = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'ButtonTakeDetailsOverlay')))
button.click()

# Check the checkbox
checkbox = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'pbCheckbox0-input')))
checkbox.click()

# Click the Submit button
submitButton = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//button[text()="Submit"]')))
submitButton.click()

# Pause the execution for 5 seconds
time.sleep(5)
driver.close()
