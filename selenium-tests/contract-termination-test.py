from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from utils import standard_begining
import os

# Open the browser and go to the login page
driver = webdriver.Firefox()

standard_begining(driver)

# Pause the execution for 5 seconds
time.sleep(5)
driver.close()
