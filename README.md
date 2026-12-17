# Hacker News Headline Scraper

## Objective

This beginner-friendly Python project makes one request to Hacker News' publicly accessible homepage, extracts the story titles, prints the results, and saves them in `headlines.txt`.

## Technologies

- Python
- Requests
- Beautiful Soup 4
- HTML parsing with Python's built-in `html.parser`

## Installation

Open the project folder in VS Code and open **Terminal > New Terminal**. In PowerShell, run:

```powershell
cd "C:\Users\syedf\Desktop\Py_Developer_Task-3"
.\.venv\Scripts\python.exe -m pip install requests beautifulsoup4
```

Package installation is only needed once. Before each run, set the terminal to UTF-8 so punctuation and non-English characters display correctly, then run the scraper:

```powershell
chcp 65001 > $null
.\.venv\Scripts\python.exe -X utf8 .\news_scraper.py
```

To view the saved headlines:

```powershell
Get-Content -Encoding UTF8 .\headlines.txt
```

## Output

The terminal displays a neatly formatted numbered list of Hacker News stories, followed by the total. The program writes the same titles, one per line, to `headlines.txt` in the project folder. If no titles are found, it prints a message and a count of zero. Connection, timeout, HTTP, and file-writing errors are reported in the terminal. The output file is cleared before each request so an unsuccessful run won't leave old headlines looking current.

To verify the saved results, open `headlines.txt` in VS Code or run this in the terminal:

```powershell
Get-Content -Encoding UTF8 .\headlines.txt
```

## Responsible use

The scraper requests only the Hacker News homepage once per run, sends a descriptive User-Agent, and does not retry or access restricted pages. Hacker News' `robots.txt` specifies a 30-second crawl delay for general agents; wait at least 30 seconds between runs. Review its current robots.txt and terms before reusing or adapting this project; website rules and page markup can change.
