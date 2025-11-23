
# src/parser.py

## 
import requests  
from bs4 import BeautifulSoup 
import re
from collections import Counter
from tqdm import tqdm
import os


WORD_RE = re.compile(r"\b[a-zA-Z0-9]+\b")  # simple tokenization

def fetch_text(url, session=None, cache_dir=None):
    """Return visible text for a given URL. Optionally cache HTML."""
    
    if session is None:
        session = requests.Session()
    if cache_dir:
        os.makedirs(cache_dir, exist_ok=True)
        safe = url.replace("://", "_").replace("/", "_")
        cache_file = os.path.join(cache_dir, safe + ".html")
        if os.path.exists(cache_file):
            with open(cache_file, "r", encoding="utf-8") as f:
                html = f.read()
        else:
            headers = {
                            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0 Safari/537.36"
                        }
            r = session.get(url, timeout=10,headers=headers)
            r.raise_for_status()
            html = r.text
            with open(cache_file, "w", encoding="utf-8") as f:
                f.write(html)
    else:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0 Safari/537.36"
        }
        r = session.get(url, timeout=10, headers=headers)
        r.raise_for_status()
        html = r.text

    soup = BeautifulSoup(html, "lxml")
    text = soup.get_text(separator=" ")
    return text

def tokenize(text):
    text = text.lower()
    words = WORD_RE.findall(text)
    return words

def build_url_word_counters(dataset_path, cache_dir=None):
    """
    Returns: url_list, url_to_counter
    url_list: list of URLs processed
    url_to_counter: dict[url] = Counter({word: count, ...})
    """
    url_to_counter = {}
    urls = []
    session = requests.Session()

    with open(dataset_path, "r", encoding="utf-8") as f:
        raw_urls = [line.strip() for line in f if line.strip()]
    for url in tqdm(raw_urls):
        try:
            text = fetch_text(url, session=session, cache_dir=cache_dir)
            words = tokenize(text)
            c = Counter(words)
            urls.append(url)
            url_to_counter[url] = c
        except Exception as e:
            print(f"Failed to fetch {url}: {e}")
    return urls, url_to_counter












