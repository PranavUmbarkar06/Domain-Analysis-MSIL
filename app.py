from duckduckgo_search import DDGS
from urllib.parse import urlparse
import tldextract
import whois
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import time

# Containers for categorizing websites
relevant = set()
suspicious = set()
irrelevant = set()
failed = set()

# 1. DuckDuckGo Search to collect URLs
print("🔍 Searching DuckDuckGo for 'maruti suzuki' websites...")
urls = set()

with DDGS() as ddgs:
    results = list(ddgs.text("maruti suzuki", region="wt-wt", timelimit="y", max_results=100))
    for link in results:
        href = link.get("href", "")
        if not href:
            continue
        parsed = urlparse(href)
        netloc = parsed.netloc
        if netloc.startswith("www."):
            netloc = netloc[4:]
        if netloc:
            urls.add(netloc.lower())

print(f"✅ Found {len(urls)} unique domains.")

# 2. Function to analyze each URL
def check_website(domain_input):
    domain = tldextract.extract(domain_input)
    full_domain = f"{domain.domain}.{domain.suffix}"
    domain_name = domain.domain.lower()

    print(f"\n🌐 Checking: {full_domain}")

    if "maruti" in domain_name or "suzuki" in domain_name:
        print("🔎 Domain contains 'maruti' or 'suzuki'. Performing WHOIS check...")

        try:
            w = whois.whois(full_domain)
            creation_date = w.creation_date

            if isinstance(creation_date, list):
                creation_date = creation_date[0]

            print(f"📅 Creation Date: {creation_date}")

            if creation_date and creation_date < datetime(2020, 1, 1):
                relevant.add(full_domain)
            else:
                suspicious.add(full_domain)
        except Exception as e:
            print(f"❌ WHOIS lookup failed: {e}")
            failed.add(full_domain)

    else:
        print("🕷️ Domain does not contain brand name. Scraping for keywords...")
        try:
            # Try HTTPS first, fallback to HTTP if it fails
            for scheme in ["https://", "http://"]:
                try:
                    response = requests.get(scheme + full_domain, timeout=5)
                    break
                except:
                    continue
            else:
                raise Exception("Both HTTPS and HTTP failed")

            soup = BeautifulSoup(response.text, 'html.parser')
            text = soup.get_text().lower()

            if "maruti" in text or "suzuki" in text or "maruti suzuki" in text:
                suspicious.add(full_domain)
            else:
                irrelevant.add(full_domain)
        except Exception as e:
            print(f"❌ Scraping failed: {e}")
            failed.add(full_domain)

# 3. Process all URLs
for domain in urls:
    check_website(domain)
    time.sleep(1)  # prevent rate limiting

# 4. Output results
print("\n📊 --- SUMMARY ---")
print("✅ Relevant:", sorted(relevant))
print("⚠️ Suspicious:", sorted(suspicious))
print("🚫 Irrelevant:", sorted(irrelevant))
print("❌ Failed:", sorted(failed))
