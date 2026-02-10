import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website URL
url = "https://books.toscrape.com/"

# Send request
response = requests.get(url)

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Lists to store data
titles = []
prices = []
ratings = []

# Find all books
books = soup.find_all("article", class_="product_pod")

for book in books:
    # Title
    title = book.h3.a["title"]
    titles.append(title)

    # Price
    price = book.find("p", class_="price_color").text
    prices.append(price)

    # Rating
    rating = book.p["class"][1]
    ratings.append(rating)

# Create DataFrame
data = {
    "Title": titles,
    "Price": prices,
    "Rating": ratings
}

df = pd.DataFrame(data)

# Save to CSV
df.to_csv("books_data.csv", index=False)

print("Scraping completed! File saved as books_data.csv")
