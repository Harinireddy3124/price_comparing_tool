from scraper import scrape_amazon, scrape_flipkart, scrape_ebay
from compare import compare_prices
from tabulate import tabulate

product = input("Enter product name: ")

data = []
print("\nScraping Amazon...")
data.extend(scrape_amazon(product))

print("Scraping Flipkart...")
data.extend(scrape_flipkart(product))

print("Scraping eBay...")
data.extend(scrape_ebay(product))

if not data:
    print("No products found.")
else:
    df = compare_prices(data)

    print("\nPrice Comparison:\n")
    print(tabulate(df[["site", "display_name", "price"]],
                   headers=["Site", "Product", "Price"],
                   tablefmt="grid"))

    print("\nCheapest Option:\n")
    cheapest = df.iloc[0]
    print(f"Site   : {cheapest['site']}")
    print(f"Product: {cheapest['name']}")
    print(f"Price  : ₹{cheapest['price']}")


