import requests
from bs4 import BeautifulSoup
import csv

url = "https://news.mn/en/"
response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")
     
    articles = soup.find_all("article", class_= "post")


with open("articles.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Link"])
    
    for article in articles: 
        title = article.find("h2").text
        link = article.find("a")["href"]
        

        writer.writerow([title, link])