import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime

url = "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"

headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

title = soup.find("h1").text
price = soup.find("p", class_="price_color").text

print(f"Product: {title}")
print(f"Price: {price}")

today = datetime.now().strftime("%Y-%m-%d %H:%M")
with open("price_history.csv", "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([today, title, price])
print("Price saved in price_history.csv")