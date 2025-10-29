from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
import time

class ClooTrack:
    """
    A class to handle web scraping tasks on the Magicpin website,
    including logging in, selecting items, and extracting delivery prices.
    """
    def __init__(self):
        """
        Initializes the ClooTrack class instance with the target URL and scroll pause time.
        """
        self.url = "https://magicpin.in/New-Delhi/Paharganj/Restaurant/Eatfit/store/61a193/delivery/"
        self.SCROLL_PAUSE_TIME = 10

    def chrome_options(self):
        """
        Configures Chrome WebDriver options for headless browsing and other settings
        to ensure smooth execution during scraping.
        """
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-logging")
        return chrome_options

    def driver_action(self):
        """
        Initializes and returns the Selenium WebDriver with specified Chrome options.
        This method also opens the target URL.
        """
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=self.chrome_options())
        driver.get(self.url)
        return driver

    def log_in(self, driver):
        """
        Handles the login process by clicking on the login button, entering the phone number,
        requesting an OTP, and then extracting the delivery price after interacting with the cart.
        """
        time.sleep(self.SCROLL_PAUSE_TIME)
        element = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//button[@class='user']"))
            )
        element.click()
        time.sleep(3)
        contact_number = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//input[@name='phone-num'][@type='number']"))
            )
        contact_number.clear()
        contact_number.send_keys("9848012345")
        time.sleep(3)
        send_otp = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, "//button[@class='send-otp-button active']")))
        send_otp.click()
        time.sleep(20)

        element = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//div[@class='itemCountHolder ']//button[@class='countCta add ']"))
            )
        element.click()
        time.sleep(5)
        delivery_price = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//button[@class='placeOrderSummaryCta']//span[@class='finalPrice']"))
            ).text.strip()
        print(f"Delivery Price of the Item is : {delivery_price}")

if __name__ == "__main__":
    """
    Main function to initiate the login process and extract delivery price from the Magicpin website.
    """
    task_ = ClooTrack()
    driver = task_.driver_action()
    content = task_.log_in(driver)