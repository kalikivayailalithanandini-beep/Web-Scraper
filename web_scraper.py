import requests
from bs4 import BeautifulSoup
import json

# Website URL
url = "https://quotes.toscrape.com/"

# Send HTTP request
response = requests.get(url, timeout=15)

if response.status_code == 200:

    print("Website connected successfully!")

    # Extract HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all quotes
    quotes = soup.find_all("div", class_="quote")

    data = []

    for quote in quotes:
        text = quote.find("span", class_="text").text
        author = quote.find("small", class_="author").text

        tags = [
            tag.text for tag in quote.find_all("a", class_="tag")
        ]

        data.append({
            "quote": text,
            "author": author,
            "tags": tags
        })

    # Save as JSON
    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    # Save as TXT
    with open("quotes.txt", "w", encoding="utf-8") as file:
        for item in data:
            file.write("Quote: " + item["quote"] + "\n")
            file.write("Author: " + item["author"] + "\n")
            file.write("Tags: " + ", ".join(item["tags"]) + "\n\n")

    print("Total quotes extracted:", len(data))
    print("Data saved successfully!")

else:
    print("Failed to connect to website.")