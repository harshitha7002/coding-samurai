import requests
from bs4 import BeautifulSoup

def scrape_quotes():
    url = "https://quotes.toscrape.com"
    response = requests.get(url)

    if response.status_code != 200:
        print("Failed to retrieve the web page.")
        return

    soup = BeautifulSoup(response.text, 'html.parser')

    # Extract quote blocks
    quotes = soup.find_all('div', class_='quote')

    for idx, quote in enumerate(quotes, start=1):
        text = quote.find('span', class_='text').get_text()
        author = quote.find('small', class_='author').get_text()
        tags = [tag.get_text() for tag in quote.find_all('a', class_='tag')]
        
        print(f"Quote #{idx}")
        print(f"Text   : {text}")
        print(f"Author : {author}")
        print(f"Tags   : {', '.join(tags)}")
        print("-" * 60)

if __name__ == "__main__":
    scrape_quotes()
