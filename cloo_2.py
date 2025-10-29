import requests
from itertools import cycle
import random
import time
from fake_useragent import UserAgent
from bs4 import BeautifulSoup

class ClooTrack:
    """
    A class to scrape pages from the Magicpin website with proxy rotation and user-agent spoofing.

    Attributes:
        base_url (str): The base URL of the target webpage to scrape.
        useragent (UserAgent): An instance of the fake_useragent.UserAgent class to generate random user-agents.
        proxies (list): A list of proxy addresses to be used in rotation.
        total_pages (int): The number of pages to scrape from the website.
        proxy_pool (cycle): A cyclic iterator that rotates through the list of proxies.
    """
    def __init__(self):
        """
        Initializes the ClooTrack instance with the base URL, user-agent generator,
        a list of proxies, total pages to scrape, and proxy rotation setup.
        """
        self.base_url = "https://magicpin.in/New-Delhi/Paharganj/Restaurant/Eatfit/store/61a193/delivery"
        self.useragent = UserAgent()
        self.proxies = [
            'http://158.255.77.169:80',
            'http://64.62.219.199:3128',
            'http://18.223.25.15:80',
            'http://116.125.141.115:80',
            'http://187.28.39.181:80',
            'https://88.249.83.177:1453',
            'https://203.115.101.51:82'
        ]
        self.total_pages = 10
        self.proxy_pool = cycle(self.proxies)

    def get_page(self, url):
        """
        Fetches the content of a webpage using a randomly selected proxy and a user-agent.
        Args:
            url (str): The URL of the page to scrape.
        Returns:
            str: The HTML content of the page if the request is successful.
            None: If the request fails due to an error or timeout.
        """
        proxy = next(self.proxy_pool)
        headers = {
            'User-Agent': self.useragent.random
        }

        try:
            response = requests.get(url, proxies={"http": proxy, "https": proxy}, headers=headers, timeout=10)
            response.raise_for_status()
            print(f"Successfully fetched page with proxy {proxy}")
            return response.text
        except requests.exceptions.RequestException as e:
            print(f"Request failed with proxy {proxy}, error: {e}")
            return None

    def scrape_multiple_pages(self):
        """
        Scrapes multiple pages from the target website by calling `get_page()` for each page.

        The method handles proxy rotation and retries in case of request failures.
        A random delay is introduced between requests to avoid detection.
        """
        for page_num in range(1, self.total_pages + 1):
            url = f"{self.base_url}?page={page_num}"
            page_content = None

            while page_content is None:
                page_content = self.get_page(url)
                if page_content is None:
                    print("Retrying with a different proxy...")
                    time.sleep(random.randint(3, 7))

            print(f"Processing page {page_num}...")
            soup = BeautifulSoup(page_content, 'html.parser')
            print(soup.prettify())
            time.sleep(random.randint(2, 5))  # Random delay between requests


if __name__ == "__main__":
    """
    Main entry point for the script to initialize the ClooTrack instance and start the scraping process.
    """
    task_ = ClooTrack()
    task_.scrape_multiple_pages()
