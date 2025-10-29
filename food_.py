from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from bs4 import BeautifulSoup
from webdriver_manager.chrome import ChromeDriverManager
import time
url = "https://magicpin.in/New-Delhi/Paharganj/Restaurant/Eatfit/store/61a193/delivery/"

chrome_options = webdriver.ChromeOptions()
#chrome_options.add_argument("--headless")
chrome_options.add_argument("--start-maximized")
chrome_options.add_argument("--disable-extensions")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-logging")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
driver.get(url)
time.sleep(3)

# SCROLL_PAUSE_TIME = 10
# count = 0
# # Get scroll height
# last_height = driver.execute_script("return document.body.scrollHeight")

# screen_height = driver.execute_script("return window.screen.height;") # get the screen height of the web
# print(screen_height)
# i = 1
# while True:
#     # scroll one screen height each time
#     driver.execute_script("window.scrollTo(0, {screen_height}*{i});".format(screen_height=screen_height, i=i))
#     i += 0.4
#     count = count+1
#     time.sleep(SCROLL_PAUSE_TIME)
#     # update scroll height each time after scrolled, as the scroll height can change after we scrolled the page
#     scroll_height = driver.execute_script("return document.body.scrollHeight;")
#     # Break the loop when the height we need to scroll to is larger than the total scroll height
#     if (screen_height) * i > scroll_height:
#         break

# try:
#     search = WebDriverWait(driver, 10).until(
#         EC.presence_of_element_located((By.XPATH, "//div[@class='subListings']"))
#     )
#     search.click()
#     print("Clicked on subListings.")
# except Exception as e:
#     print(f"Error occurred while clicking subListings: {e}")
soup = BeautifulSoup(driver.page_source, 'html.parser')
total_carts = soup.find('div', class_="catalogItemsHolder")
cart_ = total_carts.find_all('article', class_="categoryListing")
for cart in cart_:
    div_tag = cart.find('div')
    section_tags = cart.find_all('section', class_="categoryItemHolder")
    for section_tag in section_tags:
        div_inn = section_tag.find('div')
        article_tag = div_inn.find('article', class_="itemInfo")
        item_name = article_tag.find('p', class_="itemName")
        item_name_ = item_name.get_text(strip=True) if item_name else None
        print(item_name_)
        # p_tags = article_tag.find_all('p')
        # for p_tag in p_tags:
        #     price_spans = p_tag.find_all('span', class_="itemPrice")
        #     non_discounted_price = None
        #     discounted_price = None
        #     for span in price_spans:
        #         # Check if it's a non-discounted price
        #         if 'nonDiscountedPrice' in span.get('class', []): # The class attribute of an HTML element is typically a list of classes applied to that element, Here, the class attribute contains ['itemPrice', 'nonDiscountedPrice'].

        #             non_discounted_price = span.get_text(strip=True)
        #         else:
        #             discounted_price = span.get_text(strip=True)
        #     if non_discounted_price or discounted_price:
        #         print("Non-Discounted Price:", non_discounted_price)
        #         print("Discounted Price:", discounted_price)