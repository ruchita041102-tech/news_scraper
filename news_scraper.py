import requests
from bs4 import BeautifulSoup

def fetch_headlines(url, tag_name, class_name=None):
    try:
        # Send request to website
        response = requests.get(url)
        response.raise_for_status()

        # Parse HTML
        soup = BeautifulSoup(response.text, "html.parser")

        # Find headlines
        if class_name:
            headlines = soup.find_all(tag_name, class_=class_name)
        else:
            headlines = soup.find_all(tag_name)

        # Extract text
        print("\n--- News Headlines ---\n")
        for i, headline in enumerate(headlines, start=1):
            text = headline.get_text(strip=True)
            if text:
                print(f"{i}. {text}")

    except requests.exceptions.RequestException as e:
        print("Error fetching data:", e)


# ==========================
# 🔹 Example 1: BBC News
# ==========================
url = "https://www.bbc.com/news"
fetch_headlines(url, "h3")

# ==========================
# 🔹 Example 2: Times of India
# ==========================
# url = "https://timesofindia.indiatimes.com"
# fetch_headlines(url, "span", "w_tle")