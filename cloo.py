from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from bs4 import BeautifulSoup
from webdriver_manager.chrome import ChromeDriverManager
import time, csv

class ClooTrack:
    """
    A class to scrape the menu items and their prices from the Magicpin URL.
    """
    def __init__(self):
        """
        Initializes the ClooTrack instance with the target URL, scroll time,
        an empty list to store the data, and a set to track previously seen items.
        """
        self.url = "https://magicpin.in/New-Delhi/Paharganj/Restaurant/Eatfit/store/61a193/delivery/"
        self.SCROLL_PAUSE_TIME = 10
        self.count = 0
        self.data = []
        self.seen_items = set()

    def chrome_options(self):
        """
        Configures Chrome WebDriver options for headless browsing and
        other configurations to ensure smooth execution.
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
        Initializes and returns the Selenium WebDriver with the specified Chrome options.
        """
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=self.chrome_options())
        driver.get(self.url)
        return driver

    def scroll_page(self, driver):
        """
        The function waits for specific elements to load and then clicks on them to load additional menu items.
        """
        time.sleep(self.SCROLL_PAUSE_TIME)
        try:
            print("Checking for the subListings element")
            elements = WebDriverWait(driver, 10).until(
                EC.presence_of_all_elements_located((By.XPATH, "//div[@class='subListings']"))
            )
            for element in elements:
                try:
                    element.click()
                    time.sleep(2)
                    print("Clicked on a subListings element.")
                except Exception as click_error:
                    print(f"Error clicking subListings: {click_error}")
        except (TimeoutException, NoSuchElementException) as e:
            print(f"No subListings elements found in this scroll. {e}")
        time.sleep(self.SCROLL_PAUSE_TIME)
        self.get_page_content(driver)

    def get_page_content(self, driver):
        """
        Extracts the menu items and their prices from the loaded page content.
        """
        print("Entered the Page Content Function")
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        total_carts = soup.find('div', class_="catalogItemsHolder")
        cart_ = total_carts.find_all('article', class_="categoryListing")
        for cart in cart_:
            div_tag = cart.find('div')
            section_tags = div_tag.find_all('section', class_="categoryItemHolder")
            for section_tag in section_tags:
                div_inn = section_tag.find('div')
                article_tag = div_inn.find('article', class_="itemInfo")
                self.get_item_info(article_tag)

    def get_item_info(self, info):
        """
        Extracts the name and prices (discounted and non-discounted) of a menu item.
        """
        print("Entered the Item Info Function")
        item_name = info.find('p', class_="itemName")
        item_name_ = item_name.get_text(strip=True) if item_name else None
        p_tags = info.find_all('p')
        for p_tag in p_tags:
            price_spans = p_tag.find_all('span', class_="itemPrice")
            non_discounted_price = None
            discounted_price = None
            for span in price_spans:
                if 'nonDiscountedPrice' in span.get('class', []):
                    non_discounted_price = span.get_text(strip=True)
                else:
                    discounted_price = span.get_text(strip=True)
            if non_discounted_price or discounted_price:
                print("Non-Discounted Price:", non_discounted_price)
                print("Discounted Price:", discounted_price)
                json_date = {'Item Name':item_name_,
                             "Non Discount Price":non_discounted_price,
                             "Discount Price":discounted_price,
                             }
                self.data.append(json_date)

    def write_to_csv(self):
        """
        Writes the extracted data (item names and prices) to a CSV file.
        The data is filtered to ensure no duplicates are written.
        """
        print("Entered the CSV Creating Function")
        unique_data = []
        if self.data:
            for item in self.data:
                item_name = item['Item Name']
                if item_name not in self.seen_items:
                    unique_data.append(item)
                    self.seen_items.add(item_name)
        if unique_data:
            with open("magicpin_.csv", 'a+', newline='', encoding='utf-8') as file_:
                writer = csv.DictWriter(file_, fieldnames=self.data[0].keys())
                if file_.tell() == 0:
                    writer.writeheader()
                writer.writerows(unique_data)
            self.data.clear()
        else:
            print("No data to write to CSV.")


if __name__ == "__main__":
    """
    Main function that initiates the scraping process.
    """
    task_ = ClooTrack()
    driver = task_.driver_action()
    content = task_.scroll_page(driver)
    task_.write_to_csv()
