from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

Options=Options()
Options.add_experimental_option("detach",True)

Service=Service(ChromeDriverManager().install())
driver=webdriver.Chrome(service=Service,options=Options)

driver.get("https://www.facebook.com/")



#In-case you may get confused remember how you made sectons for each and you are using ID not anything else because you are using ID for every section if yu used something else you will specify it
driver.find_element(By.ID,"email").send_keys("")  #If you are not using Env for credentials you may write it here
driver.find_element(By.ID,"pass").send_keys("")
driver.find_element(By.NAME,"login").click()

driver.maximize_window()

