from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


def get_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--disable-blink-features=AutomationControlled")
    return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)


def scrape_amazon(product):
    driver = get_driver()
    driver.get(f"https://www.amazon.in/s?k={product.replace(' ', '+')}")
    time.sleep(3)

    results = []
    items = driver.find_elements(By.CSS_SELECTOR, "div[data-component-type='s-search-result']")

    for item in items[:5]:
        try:
            name = item.find_element(By.CSS_SELECTOR, "h2 span").text
            price = item.find_element(By.CLASS_NAME, "a-price-whole").text.replace(",", "")
            results.append({"site": "Amazon", "name": name, "price": int(price)})
        except:
            pass

    driver.quit()
    return results


def scrape_flipkart(product):
    driver = get_driver()
    driver.get(f"https://www.flipkart.com/search?q={product.replace(' ', '%20')}")
    time.sleep(4)

    results = []
    items = driver.find_elements(By.CSS_SELECTOR, "div._1AtVbE")

    for item in items:
        try:
            name = item.find_element(By.CLASS_NAME, "_4rR01T").text
            price = item.find_element(By.CLASS_NAME, "_30jeq3").text.replace("₹", "").replace(",", "")
            results.append({"site": "Flipkart", "name": name, "price": int(price)})
        except:
            pass

    driver.quit()
    return results


def scrape_ebay(product):
    driver = get_driver()
    driver.get(f"https://www.ebay.com/sch/i.html?_nkw={product.replace(' ', '+')}")
    time.sleep(3)

    results = []
    items = driver.find_elements(By.CLASS_NAME, "s-item")

    for item in items[:5]:
        try:
            name = item.find_element(By.CLASS_NAME, "s-item__title").text
            price = item.find_element(By.CLASS_NAME, "s-item__price").text.replace("$", "").replace(",", "").split()[0]
            results.append({"site": "eBay", "name": name, "price": int(float(price))})
        except:
            pass

    driver.quit()
    return results
