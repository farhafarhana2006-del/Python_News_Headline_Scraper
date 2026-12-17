from pathlib import Path

import requests
from bs4 import BeautifulSoup


NEWS_URL = "https://news.ycombinator.com/"
HEADLINE_SELECTOR = "span.titleline > a"
HEADERS = {
    "User-Agent": "NewsHeadlineScraper/1.0 (educational project)"
}


def fetch_headlines():
    """Fetch Hacker News and return its non-empty story titles."""
    response = requests.get(NEWS_URL, headers=HEADERS, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    headlines = []

    for link in soup.select(HEADLINE_SELECTOR):
        headline = " ".join(link.get_text(" ", strip=True).split())
        if headline and headline not in headlines:
            headlines.append(headline)

    return headlines


def main():
    output_path = Path(__file__).with_name("headlines.txt")

    try:
        output_path.write_text("", encoding="utf-8")
        headlines = fetch_headlines()
        output_path.write_text("\n".join(headlines), encoding="utf-8")
    except requests.exceptions.HTTPError as error:
        print(f"The news website returned an HTTP error: {error}")
        return
    except requests.exceptions.ConnectionError as error:
        print(f"Could not connect to the news website: {error}")
        return
    except requests.exceptions.Timeout as error:
        print(f"The request to Hacker News timed out: {error}")
        return
    except requests.exceptions.RequestException as error:
        print(f"The news request failed: {error}")
        return
    except OSError as error:
        print(f"Could not write headlines.txt: {error}")
        return
    except Exception as error:
        print(f"An unexpected error occurred: {error}")
        return

    if not headlines:
        print("No headlines were found on the Hacker News homepage.")
        print("Total headlines: 0")
        return

    print("\n" + "=" * 72)
    print("LATEST HEADLINES FROM HACKER NEWS")
    print("=" * 72)
    for number, headline in enumerate(headlines, start=1):
        print(f"{number:2}. {headline}")

    print("=" * 72)
    print(f"Total headlines: {len(headlines)}")
    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    main()
