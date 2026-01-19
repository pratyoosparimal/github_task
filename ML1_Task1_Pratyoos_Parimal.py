import os
import re
import requests
from bs4 import BeautifulSoup

def get_article_page():
    """Fetch HTML content from a hardcoded Medium article URL."""
    url = "https://web.archive.org/web/20191126074327/https://medium.com/@subashgandyer/papa-what-is-a-neural-network-c5e5cc427c7"
    response = requests.get(url)
    response.raise_for_status()
    return BeautifulSoup(response.text, 'html.parser'), url

def extract_text(soup, url):
    """Extract all paragraph text and include the source URL at the top."""
    content = f"url: {url}\n\n"
    for para in soup.find_all('p'):
        content += para.get_text() + "\n\n"
    return content

def clean_text(text):
    """Clean up HTML artifacts (if any) using regex."""
    replace_tags = {"<br>": "\n", "<br/>": "\n", "<li>": "\n"}
    for tag, repl in replace_tags.items():
        text = text.replace(tag, repl)
    return re.sub(r'\<.*?\>', '', text)

def save_to_file(text):
    """Save the cleaned text to a fixed filename in scraped_articles/."""
    folder = "scraped_articles"
    os.makedirs(folder, exist_ok=True)

    filename = "papa-what-is-a-neural-network.txt"
    filepath = os.path.join(folder, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"Article saved to: {filepath}")

# ---- Main Execution ----
soup, url = get_article_page()
raw_text = extract_text(soup, url)
clean = clean_text(raw_text)
save_to_file(clean)