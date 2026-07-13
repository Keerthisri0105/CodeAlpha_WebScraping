import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

data = []

for book in books[:5]:   # Only 5 books

    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").text
    rating = book.p["class"][1]
    availability = book.find("p", class_="instock availability").text.strip()

    data.append([title, price, rating, availability])

df = pd.DataFrame(
    data,
    columns=["Title", "Price", "Rating", "Availability"]
)

print(df)

df.to_csv("books_data.csv", index=False)

print("\nCSV File Created Successfully!")