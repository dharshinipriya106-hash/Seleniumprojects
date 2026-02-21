import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope="session")
def driver():
    
 
    chrome_options = Options()
    
    web_driver = webdriver.Chrome(options=chrome_options)
    web_driver.maximize_window()
   

   
    yield web_driver

   
    web_driver.quit()
  