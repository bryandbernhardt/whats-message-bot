# LIBS
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains

# HABILITAR RELATIVE IMPORTS
import sys
from pathlib import Path
file = Path(__file__).resolve()
parent, root = file.parent, file.parents[1]
sys.path.append(str(root))

# COMPONENTS
from model.contact_model import Contact

class ContactController:
    def __init__(self, contact):
        self.contact = contact

    def start(groupName, messageText):
      driver = webdriver.Chrome()
      driver.get('https://web.whatsapp.com/')
      time.sleep(20)
      
        # BUSCAR GRUPO
      searchInput = driver.find_element(By.CLASS_NAME, 'selectable-text')
      time.sleep(3)

      searchInput.click()
      searchInput.send_keys(groupName)
      searchInput.send_keys(Keys.ENTER)
      time.sleep(2)

      groupHeader = driver.find_element(By.XPATH,'//div[@title="Profile Details"]')
      groupHeader.click()
      time.sleep(2)

      iframe = driver.find_element(By.XPATH, '//span[@class="cw3vfol9 _11JPr selectable-text copyable-text"]')
      ActionChains(driver).scroll_to_element(iframe).perform()

      time.sleep(2)
      groupMembers = driver.find_elements(By.XPATH, '//span[@class="cw3vfol9 _11JPr selectable-text copyable-text"]')

      numbers = []
      i = 0
      for member in groupMembers:
        time.sleep(2)
        memberElements = driver.find_elements(By.XPATH, '//span[@class="cw3vfol9 _11JPr selectable-text copyable-text"]')
        ActionChains(driver).scroll_to_element(memberElements[i]).perform()
        memberElements[i].click()
        time.sleep(2)

        try:
          driver.find_element(By.XPATH, '//span[@class="seopfc61 i539y0ga _11JPr"]')
        except:
          number = driver.find_element(By.XPATH, '//span[@class="enbbiyaj e1gr2w1z hp667wtd"]').text
          print(number)
          numbers.append(number)
        finally:
          time.sleep(4)
          closeButton = driver.find_element(By.XPATH, '//div[@class="kk3akd72 svlsagor fewfhwl7 ajgl1lbb ltyqj8pj"]')
          closeButton.click()
          i += 1