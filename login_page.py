from selenium.webdriver.common.by import By
from utilities.base_page import BasePage

class LoginPage(BasePage):

   USERNAME = (By.ID, "username")
   PASSWORD = (By.ID, "password")
   LOGIN_BUTTON = (By.ID, "login")

   def __init__(self, driver):
      super().__init__(driver)

   def login(self,username,password):
      self.enter_text(self.USERNAME, username)
      self.enter_text(self.PASSWORD, password)
      self.click(self.LOGIN_BUTTON)