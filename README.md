Product and Price Comparison Tool
Description

The Product and Price Comparison Tool collects product information from multiple online shopping websites and displays it in one place. Users can search for a product and compare prices, ratings, and specifications across different platforms to find the best deal.

Features
Product search functionality
Price comparison across multiple websites
Product rating comparison
Specification comparison
Data cleaning and duplicate removal
Easy-to-read comparison output
Technologies Used
Python
Pandas
BeautifulSoup (Web Scraping)
Requests
APIs (if available)
Requirements

Install the required libraries:

pip install pandas beautifulsoup4 requests
How to Run
Clone the repository:
git clone <repository-url>
Navigate to the project folder:
cd Product-Price-Comparison-Tool
Run the program:
python product_comparison.py
Project Workflow
Collect product data from online shopping websites.
Extract product details such as:
Product Name
Price
Rating
Specifications
Clean and organize the collected data.
Search and match products from different sources.
Display comparison results for users.
Folder Structure
Product-Price-Comparison-Tool/
│
├── product_comparison.py
├── README.md
├── products.csv
└── requirements.txt
Sample Output
Enter Product Name: iPhone 15

--------------------------------------------------
Website       Price      Rating
--------------------------------------------------
Amazon        ₹69,999    4.5
Flipkart      ₹68,499    4.4
Croma         ₹70,200    4.6
--------------------------------------------------
Best Deal: Flipkart - ₹68,499
Future Enhancements
Real-time price updates
Graphical user interface
Price drop alerts
Product recommendation system
Advanced filtering options
Author

Harini Reddy

License

This project is developed for educational and learning purposes.
