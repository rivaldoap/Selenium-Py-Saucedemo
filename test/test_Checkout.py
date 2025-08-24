import unittest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from ddt import ddt, data, unpack
import time
from pages.login_page import LoginPage
from pages.cart_page import AllProductPage

# CO Product
@ddt
class C1AddToCart(unittest.TestCase):
    def setUp(self):
        options = Options()
        options.add_argument("--incognito")             #membuka chrome dalam mode incognito
        options.add_experimental_option("excludeSwitches", ["enable-logging"])
        options.add_argument("--log-level=3")  # 0=INFO, 1=WARNING, 2=ERROR, 3=FATAL
        self.driver = webdriver.Chrome(options=options)
        self.driver.maximize_window()
        self.login_page = LoginPage(self.driver)
        self.cart_page = AllProductPage(self.driver)      #memuat pages cart_page.py dan class AllProductPage
        self.login_page.load()
        self.login_page.fill_field_login("standard_user", "secret_sauce")
        self.login_page.click_login()

    @data(
        ("John", "Doe", "12345"),           # Valid
        ("", "Doe", "12345"),               # Invalid Tanpa Firstname
        ("John", "", "12345"),              # Invalid Tanpa Lastname
        ("John", "Doe", ""),                # Invalid Tanpa ZIP/Postal Code
        ("", "", "")                        # Invalid Tanpa Mengisi Semua Field
        )

    @unpack
    def test_01_choiceProduct(self, firstname, lastname, zip_postalcode):
        assert "Swag Labs" in self.driver.title
        print("\n============= Website opened successfully (SHOPPING CART) =============")
        #Memilih Produk
        self.cart_page.P_SauceLabsBackpack()
        time.sleep(1)
        self.cart_page.P_SauceLabsBikeLight()
        time.sleep(1)
        
        #MENUJU MENU UNTUK MELIHAT PRODUK YANG SUDAH DITAMBAHKAN
        self.cart_page.btnMenu()
        time.sleep(1)

        #CLICK CO
        self.cart_page.btnCheckout()
        time.sleep(1)
    
        self.cart_page.fiil_field_info(firstname, lastname, zip_postalcode)
        self.cart_page.click_Continue()
        time.sleep(1)
        
        if firstname and lastname and zip_postalcode:
            self.cart_page.click_Finish()
            self.assertIn("checkout-complete.html", self.driver.current_url)
            print("✅ CHECKOUT BERHASIL ✅")
        else:
            error_message = self.driver.find_element(By.CSS_SELECTOR, ".error-message-container").text
            self.assertIn("Error", error_message)
            print(f"❌ CHECKOUT GAGAL!: {error_message}")
    
# ========================== TANPA PILIH PRODUK ========================== #
    def test_02_noChoiceProduct(self):
        assert "Swag Labs" in self.driver.title
        print("\n============= Website opened successfully (SHOPPING CART) =============")
        time.sleep(1)
        
        #MENUJU MENU UNTUK MELIHAT PRODUK YANG SUDAH DITAMBAHKAN
        print("============= CHECKOUT TANPA PILIH PRODUK =============")
        self.cart_page.btnMenu()
        self.assertIn("cart.html", self.driver.current_url)
        time.sleep(1)

        #CLICK CO
        self.cart_page.btnCheckout()
        time.sleep(1)
    
        self.cart_page.fiil_field_info("Valdo", "Val", "54321")
        time.sleep(0.5)
        self.cart_page.click_Continue()
        time.sleep(1)
        
        self.cart_page.click_Finish()
        self.assertIn("checkout-complete.html", self.driver.current_url)
        print("✅ CHECKOUT BERHASIL ✅")
    
    def tearDown(self):
        time.sleep(2)
        self.driver.quit()

if __name__ == "__main__":
    unittest.main(verbosity=2)