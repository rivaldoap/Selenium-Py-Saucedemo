from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
    
    # MEMBUKA WEBSITE 
    def load(self):
        self.driver.get("https://www.saucedemo.com/")
    
    # LOCATOR UNTUK MENGISI FIELD USERNAME & PASSWORD
    def fill_field_login(self, username, password):
        self.driver.find_element(By.ID, "user-name").send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
    
    # TOMBOL LOGIN
    def click_login(self):
        self.driver.find_element(By.XPATH, "//input[@id='login-button']").click()