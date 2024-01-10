from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import utils as u
import contract_termination_utils as ctu
import os

# Open the browser and go to the login page
driver = webdriver.Firefox()
driver.maximize_window()

u.standard_begining(driver)

ctu.standard_contract_termination_begining(driver, 'Continue Law Codification', 'Continue Law Codification')

# Pause the execution for 5 seconds
time.sleep(5)
driver.close()