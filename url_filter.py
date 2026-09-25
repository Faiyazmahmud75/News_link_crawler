import requests
import csv
import time
from tqdm import tqdm
from bs4 import BeautifulSoup
from db.db_helpers import (
    get_urls_by_source,
    mark_url_as_filtered,
    mark_url_as_invalid,
)

source = "Kaler Kantho"
urls = get_urls_by_source(source, batch_size=1000)

invalid_multimedia = []
invalid_template = []

print(f"🔍 Checking {len(urls)} URLs from source: {source}")

for url in tqdm(urls, desc="Processing URLs", unit="url"):
    try:
        # 1. Multimedia check
        if url.startswith("https://www.kalerkantho.com/multimedia"):
            tqdm.write(f"[X] Multimedia invalid: {url} | Status: skipped (media)")
            invalid_multimedia.append((url, "skipped"))
            mark_url_as_invalid(url)
            continue

        # 2. Request
        r = requests.get(url, timeout=6)
        status_code = r.status_code

        # 3. Check 404 error page
        soup = BeautifulSoup(r.content, "html.parser")
        h1_tag = soup.find("h1", class_="d-block")
        if h1_tag and "কিছু পাওয়া যায়নি" in h1_tag.get_text(strip=True):
            tqdm.write(f"[X] Template invalid: {url} | Status: {status_code}")
            invalid_template.append((url, status_code))
            mark_url_as_invalid(url)
            continue

        # 4. Valid URL
        mark_url_as_filtered(url)
        time.sleep(0.5)

    except requests.exceptions.RequestException as e:
        tqdm.write(f"[!] Request error for {url}: {e}")
        invalid_template.append((url, "exception"))
        mark_url_as_filtered(url)
        time.sleep(1)

# === Save results ===

def save_csv(filename, url_status_pairs):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["url", "status"])
        for url, status in url_status_pairs:
            writer.writerow([url, status])

save_csv("invalid_multimedia_urls.csv", invalid_multimedia)
save_csv("invalid_template_urls.csv", invalid_template)

print(f"\n Done.\n Saved {len(invalid_multimedia)} multimedia and {len(invalid_template)} template-invalid URLs with status codes.")
