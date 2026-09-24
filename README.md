# News Article Crawler

A Python-based web-scraping project for collecting structured articles from selected Bangladeshi news websites. The extracted data can support academic research, dataset preparation, and downstream natural-language or political-analysis workflows.

> **Responsible use:** Use this project only for lawful, ethical research. Respect each publisher's terms of service, robots.txt directives, copyright, rate limits, and applicable privacy and data-protection laws. Do not use the crawler to overload websites or republish protected content without permission.

## Features

- Extracts article metadata and body text from supported news sources.
- Uses a common scraper interface with source-specific parsers.
- Collects the headline, author, article content, publication information, and source name when available.
- Includes a sitemap crawler for discovering article URLs from daily sitemaps.
- Writes the results of the main scraper to a CSV file for analysis.

## Supported sources

The main scraper currently includes parsers for:

- Samakal
- Prothom Alo
- Kaler Kantho
- Bhorer Kagoj
- BD Pratidin

Website HTML structures change over time, so individual parsers may need maintenance when a publisher updates its layout.

## Requirements

- Python 3.9 or newer
- The packages listed in [`requirements.txt`](requirements.txt)

Python 3.9+ is recommended because the project uses recent versions of pandas and Beautiful Soup.

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Faiyazmahmud75/News_article_crawler.git
   cd News_article_crawler
   ```

2. Create and activate a virtual environment (recommended):

   **macOS/Linux**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   **Windows PowerShell**

   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Install the dependencies:

   ```bash
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```

## Usage

### Scrape the configured article URLs

The URLs processed by the main program are defined in `URLS` in [`main.py`](main.py). Review and replace these examples with URLs you are authorized to access before running the crawler.

```bash
python main.py
```

The script attempts each configured URL, continues when an individual URL fails, and saves successful results to:

```text
scrapped_data.csv
```

The filename is retained for compatibility with the current implementation; “scraped” is the correct spelling in general usage.

### Output format

The CSV contains the fields returned by the source parsers:

| Column | Description |
| --- | --- |
| `headline` | Article headline, when available |
| `author` | Author or reporter information, when available |
| `content` | Article body text |
| `published` | Publication date/time text, when available |
| `source` | Name of the scraper/source |

Some fields may be empty because publishers do not expose the same metadata on every page.

### Discover article URLs from sitemaps

[`scrapers/url_crawler.py`](scrapers/url_crawler.py) contains a separate sitemap-based crawler for Kaler Kantho, BD Pratidin, Samakal, Prothom Alo, and Bhorer Kagoj. Its date range and sitemap templates are configured in the `newspapers` dictionary.

Run it from the repository root with:

```bash
python -m scrapers.url_crawler
```

The crawler currently prints progress and stores discovered links in memory while it runs; it does not write a results file by itself. Adjust the date range, output handling, and request rate responsibly before using it for a large collection.

## Project structure

```text
.
├── main.py                  # Runs the configured article scrapers
├── requirements.txt         # Python dependencies
├── scrapers/
│   ├── base.py              # Shared fetch-and-parse workflow
│   ├── *_*.py               # Source-specific article parsers
│   └── url_crawler.py       # Sitemap URL discovery
├── utils/
│   └── helpers.py           # Text-cleaning helpers
└── db/
    └── supabase_client.py   # Optional Supabase client helper
```

## Configuration and development notes

- Add or remove article URLs in `main.py` through the `URLS` mapping.
- Add a new source by creating a scraper class that inherits from `BaseScraper` and implementing `parse()`.
- Keep credentials out of source control. The optional Supabase helper reads `Supabase_Url` and `Supabase_Key` from environment variables; do not commit those values.
- Inspect publisher policies and test parsers against current pages before collecting data.

## Limitations

- Scraping depends on the current HTML structure of each publisher.
- The project uses fixed URLs in `main.py`; it is not currently a general search or feed service.
- Network failures, blocked requests, missing metadata, and layout changes can produce incomplete results.
- The sitemap crawler's current results are held in memory and are not persisted automatically.

## License

No license is currently included in this repository. Unless a license is added, the repository's contents should not be assumed to be available for unrestricted reuse.
