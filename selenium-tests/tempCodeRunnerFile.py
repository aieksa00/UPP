standard_begining(driver):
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
