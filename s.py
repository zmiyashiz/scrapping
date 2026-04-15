import requests
from bs4 import BeautifulSoup
import csv

#step 1

url = 'https://books.toscrape.com/'
response = requests.get(url)

#step2

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")
#step 3

    books = soup.find_all("article", class_="product_pod")
    print(f"Found {len(books)} books on this page")

#step 4
with open("books.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Price", "Availability"])

    for book in books: #tittle, price, availability
        title = book.find("h3").find("a")["title"]
        price = book.find("p", class_="price_color").text
        availability = book.find("p", class_="instock availability").text.strip()

        writer.writerow([title, price, availability])

print(books)