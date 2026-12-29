import requests
from bs4 import BeautifulSoup

# Website URL
url = "https://quotes.toscrape.com/"

try:
    # Send request to website
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    # Extract webpage content
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all quotes
    quotes = soup.find_all("span", class_="text")
    authors = soup.find_all("small", class_="author")

    # Save quotes into a file
    with open("quotes.txt", "w", encoding="utf-8") as file:
        for quote, author in zip(quotes, authors):
            file.write(quote.text + "\n")
            file.write("Author: " + author.text + "\n")
            file.write("-" * 50 + "\n")

    print("Quotes scraped successfully!")
    print("Saved in quotes.txt")

except requests.exceptions.RequestException as error:
    print("Website connection error:", error)

except Exception as error:
    print("An error occurred:", error)