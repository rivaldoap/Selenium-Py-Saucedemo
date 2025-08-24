from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CartPage:
    def __init__(self, driver):
        self.driver = driver
    
    def Sort_ZToA(self):
        self.driver.find_element(By.XPATH, "//option[@value='za']").click()

    def SortLowHigh(self):
        self.driver.find_element(By.XPATH, "//option[@value='lohi']").click()

    def SortHighLow(self):
        self.driver.find_element(By.XPATH, "//option[@value='hilo']").click()

class AllProductPage:
    def __init__(self, driver):
        self.driver = driver
    
    #P_ : Untuk menambahkan produk
    #R_ : Untuk menghapus produk langsung tanpa harus ke menu cart
    def P_SauceLabsBackpack(self):
        self.driver.find_element(By.XPATH, "//button[@id='add-to-cart-sauce-labs-backpack']").click()
    def R_SauceLabsBackpack(self):
        self.driver.find_element(By.CSS_SELECTOR, "#remove-sauce-labs-backpack").click()

    def P_SauceLabsBikeLight(self):
        self.driver.find_element(By.XPATH, "//button[@id='add-to-cart-sauce-labs-bike-light']").click()
    def R_SauceLabsBikeLight(self):
        self.driver.find_element(By.CSS_SELECTOR, "#remove-sauce-labs-bike-light").click()
        
    def P_SauceLabsBoltTShirt(self):
        self.driver.find_element(By.XPATH, "//button[@id='add-to-cart-sauce-labs-bolt-t-shirt']").click()
    def R_SauceLabsBoltTShirt(self):
        self.driver.find_element(By.CSS_SELECTOR, "#add-to-cart-sauce-labs-bolt-t-shirt").click()
    
    def P_SauceLabsFleeceJacket(self):
        self.driver.find_element(By.XPATH, "//button[@id='add-to-cart-sauce-labs-fleece-jacket']").click()
    def R_SauceLabsFleeceJacket(self):
        self.driver.find_element(By.CSS_SELECTOR, "#remove-sauce-labs-fleece-jacket").click()
    
    def P_SauceLabsOnesie(self):
        self.driver.find_element(By.XPATH, "//button[@id='add-to-cart-sauce-labs-onesie']").click()
    def R_SauceLabsOnesie(self):
        self.driver.find_element(By.CSS_SELECTOR, "#remove-sauce-labs-onesie").click()
        
    def P_TestAllTheThingsTShirtRed(self):
        self.driver.find_element(By.XPATH, "//button[@id='add-to-cart-test.allthethings()-t-shirt-(red)']").click()
    def R_TestAllTheThingsTShirtRed(self):
        self.driver.find_element(By.CSS_SELECTOR, "button[id='remove-test.allthethings()-t-shirt-(red)']").click()

    def btnMenu(self):
        self.driver.find_element(By.XPATH, "//a[@class='shopping_cart_link']").click()
    
    def btnContinueShopping(self):
        #WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='continue-shopping']"))).click()
        self.driver.find_element(By.XPATH, "//button[@id='continue-shopping']").click()
    
    def btnCheckout(self):
        self.driver.find_element(By.ID, "checkout").click()
    
    #INPUT FIELD FIRST NAME, LAST NAME, ZIP/POSTAL CODE
    def fiil_field_info(self, firstname, lastname, zip_postalcode):
        self.driver.find_element(By.CSS_SELECTOR, "#first-name").send_keys(firstname)
        self.driver.find_element(By.XPATH, "//input[@id='last-name']").send_keys(lastname)
        self.driver.find_element(By.ID, "postal-code").send_keys(zip_postalcode)
    
    def click_Continue(self):
        self.driver.find_element(By.XPATH, "//input[@id='continue']").click()

    def click_Finish(self):
        self.driver.find_element(By.CSS_SELECTOR, "#finish").click()