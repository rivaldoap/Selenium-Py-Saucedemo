import unittest
import time
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from ddt import ddt, data, unpack
#Memanggil file login_page.py dan import class yang ada pada file tersebut
from pages.login_page import LoginPage

#login dengan DDT
@ddt
class LoginDDT(unittest.TestCase):
    def setUp(self):
        print("\n============================================================================================")
        print("🚀 Memulai Test Login (DDT Mode)")
        print("🌐 Membuka Browser Chrome (Incognito Mode)")
        options = ChromeOptions()
        options.add_argument("--incognito")             #membuka chrome dalam mode incognito
        options.add_experimental_option("excludeSwitches", ["enable-logging"])
        options.add_argument("--log-level=3")  # 0=INFO, 1=WARNING, 2=ERROR, 3=FATAL
        self.driver = webdriver.Chrome(options=options)
        self.driver.maximize_window()
        self.login_page = LoginPage(self.driver)              #memanggil class pada file POM login
    
    @data(
        ("standard_user", "secret_sauce"),              #VALID LOGIN
        ("", "secret_sauce"),                           #tanpa username
        ("standard_user", ""),                          #tanpa password
        ("std_user", "secret_sauce"),                   #invalid username
        ("std_user", "sauce123"),                       #invalid
        ("", "")                                        #tanpa username & tanpa password 
    )
    @unpack
    def test_loginDDT(self, username, password):  
        #print(f"\n📝 Menjalankan test dengan data: username='{username}', password='{password}'")      
        self.login_page.load()
        self.login_page.fill_field_login(username, password)
        print(f"\n📝 Menjalankan test dengan data: username='{username}', password='{password}'")  
        self.login_page.click_login()
        time.sleep(3)
        
        if username == "standard_user" and password == "secret_sauce":
            self.assertIn("Swag Labs", self.driver.title)
            print("✅ Login Sukses")
        else:
            error_msg = self.driver.find_element(By.CSS_SELECTOR, ".error-message-container").text
            self.assertIn("Epic sadface", error_msg)
            print(f"❌ Login gagal - Pesan: {error_msg}")

    def tearDown(self):
        self.driver.quit()