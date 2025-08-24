import unittest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
from pages.login_page import LoginPage
from pages.cart_page import CartPage,AllProductPage

class C1Login(unittest.TestCase):
    def setUp(self):
        options = Options()
        options.add_argument("--incognito")             #membuka chrome dalam mode incognito
        options.add_experimental_option("excludeSwitches", ["enable-logging"])
        options.add_argument("--log-level=3")  # 0=INFO, 1=WARNING, 2=ERROR, 3=FATAL
        self.driver = webdriver.Chrome(options=options)
        self.driver.maximize_window()
        self.login_page = LoginPage(self.driver)
        self.cart_page_sort = CartPage(self.driver)          #memuat pages cart_page.py dan class CartPage
        self.cart_page_product = AllProductPage(self.driver)
        self.login_page.load()
        self.login_page.fill_field_login("standard_user", "secret_sauce")
        self.login_page.click_login()

    def test_01_Sort_AllChoice(self):                       #Untuk klik semua sort product
        assert "Swag Labs" in self.driver.title
        print("============= Website opened successfully =============")
        #time.sleep diberikan supaya dapat melihat proses sort
        #SORT PRODUCT Z to A
        time.sleep(1)
        self.cart_page_sort.Sort_ZToA()
        dropdown_text = self.driver.find_element(By.CSS_SELECTOR, ".product_sort_container").get_attribute("value")
        assert dropdown_text == "za"
        print("Sort : Name (Z to A)")
        
        #SORT PRODUCT Low to High
        time.sleep(1)
        self.cart_page_sort.SortLowHigh()
        dropdown_text = self.driver.find_element(By.CSS_SELECTOR, ".product_sort_container").get_attribute("value")
        assert dropdown_text == "lohi"
        print("Sort : Price (low to high)")
        
        #SORT PRODUCT High to Low
        time.sleep(1)
        self.cart_page_sort.SortHighLow()
        dropdown_text = self.driver.find_element(By.CSS_SELECTOR, ".product_sort_container").get_attribute("value")
        assert dropdown_text == "hilo"
        print("Sort : Price (high to low)")
    
    def test_02_qty_product(self):
        assert "Swag Labs" in self.driver.title
        print("\n============= Website opened successfully =============")
        #time.sleep diberikan supaya dapat melihat proses sort
        
        self.cart_page_product.P_SauceLabsBackpack()
        self.cart_page_product.P_SauceLabsFleeceJacket()
        print("======================= MENAMBAHKAN 2 PRODUK =======================")
        time.sleep(1.5)
        
        cart_badge = self.driver.find_element(By.CSS_SELECTOR, ".shopping_cart_badge")
        assert cart_badge.text == "2" # ASSERT INI SESUAI JUMLAH YANG DIMASUKKAN KE KERANJANG
        print("======================= BERHASIL MENAMBAHKAN 2 PRODUK =======================")
        time.sleep(2)
    
    def test_03_remove_product(self):
        assert "Swag Labs" in self.driver.title
        print("\n============= Website opened successfully =============")
        #time.sleep diberikan supaya dapat melihat proses sort
        
        self.cart_page_product.P_SauceLabsBackpack()
        self.cart_page_product.P_SauceLabsFleeceJacket()
        cart_badge = self.driver.find_element(By.CSS_SELECTOR, ".shopping_cart_badge")
        assert cart_badge.text == "2" # ASSERT INI SESUAI JUMLAH YANG DIMASUKKAN KE KERANJANG
        print("======================= MENAMBAHKAN 2 PRODUK =======================")
        time.sleep(1.5)
        
        self.cart_page_product.R_SauceLabsBackpack()
        self.cart_page_product.R_SauceLabsFleeceJacket()
        print("======================= BERHASIL MENGHAPUS 2 PRODUK =======================")
        time.sleep(2)
    
    def test_04_remove_product_from_cart(self):
        assert "Swag Labs" in self.driver.title
        print("\n============= Website opened successfully =============")
        #time.sleep diberikan supaya dapat melihat proses sort
        
        self.cart_page_product.P_SauceLabsBackpack()
        self.cart_page_product.P_SauceLabsFleeceJacket()
        cart_badge = self.driver.find_element(By.CSS_SELECTOR, ".shopping_cart_badge")
        assert cart_badge.text == "2" # ASSERT INI SESUAI JUMLAH YANG DIMASUKKAN KE KERANJANG
        print("======================= MENAMBAHKAN 2 PRODUK =======================")
        time.sleep(1)
        
        self.cart_page_product.btnMenu()
        # Menghapus produk dari menu cart
        self.cart_page_product.R_SauceLabsBackpack()
        self.cart_page_product.R_SauceLabsFleeceJacket()
        print("======================= MENGHAPUS 2 PRODUK DARI MENU CART =======================")
        time.sleep(1.5)
    
    def test_05_add_product_from_cart(self):
        assert "Swag Labs" in self.driver.title
        print("\n============= Website opened successfully =============")
        #time.sleep diberikan supaya dapat melihat proses sort
        
        self.cart_page_product.P_SauceLabsBackpack()
        self.cart_page_product.P_SauceLabsFleeceJacket()
        cart_badge = self.driver.find_element(By.CSS_SELECTOR, ".shopping_cart_badge")
        assert cart_badge.text == "2" # ASSERT INI SESUAI JUMLAH YANG DIMASUKKAN KE KERANJANG
        print("======================= MENAMBAHKAN 2 PRODUK =======================")
        time.sleep(1)
        
        self.cart_page_product.btnMenu()
        # Menambah produk dari menu cart
        self.cart_page_product.btnContinueShopping()
        self.assertIn("Swag Labs", self.driver.title)
        print("======================= KEMBALI KE MENU INVENTORY UNTUK MENAMBAHKAN PRODUK =======================")
        
        self.cart_page_product.P_SauceLabsOnesie()
        cart_badge = self.driver.find_element(By.CSS_SELECTOR, ".shopping_cart_badge")
        assert cart_badge.text == "3" # ASSERT INI SESUAI JUMLAH YANG DIMASUKKAN KE KERANJANG
        print("======================= TOTAL MENJADI 3 PRODUK =======================")
        time.sleep(1.5)
        
    def tearDown(self):
        self.driver.quit()