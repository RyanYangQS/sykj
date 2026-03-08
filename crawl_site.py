import requests
from bs4 import BeautifulSoup
import json
import os
from urllib.parse import urljoin, urlparse
import time

BASE_URL = "http://www.firststate.com.cn/"
START_URL = "http://www.firststate.com.cn/"
VISITED = set()
DATA = {}

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36"
}

def is_valid_url(url):
    parsed = urlparse(url)
    return bool(parsed.netloc) and bool(parsed.scheme)

def get_page_content(url):
    if url in VISITED:
        return
    print(f"Crawling: {url}")
    VISITED.add(url)
    
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.encoding = 'utf-8' # Ensure correct encoding
        if response.status_code != 200:
            print(f"Failed to retrieve {url}: Status {response.status_code}")
            return

        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Basic metadata
        title = soup.title.string.strip() if soup.title else "No Title"
        
        # Extract main content - heuristic approach
        # Looking for common content containers or just body text if specific ones fail
        content_div = soup.find('div', class_='content') or soup.find('div', class_='main') or soup.body
        text_content = content_div.get_text(separator='\n', strip=True) if content_div else ""
        
        # Extract images
        images = []
        for img in soup.find_all('img'):
            src = img.get('src')
            if src:
                full_src = urljoin(url, src)
                images.append(full_src)

        # Store data
        page_path = urlparse(url).path
        if page_path == "" or page_path == "/":
            page_name = "home"
        else:
            page_name = page_path.strip("/").replace("/", "_") or "home"

        DATA[page_name] = {
            "url": url,
            "title": title,
            "content": text_content,
            "images": images
        }

        # Find internal links to continue crawling
        # Only follow links within the same domain
        for link in soup.find_all('a'):
            href = link.get('href')
            if not href:
                continue
            
            full_url = urljoin(url, href)
            parsed_full = urlparse(full_url)
            
            # Check if internal link and not already visited
            if parsed_full.netloc == urlparse(BASE_URL).netloc:
                # Filter out common non-content extensions
                if not any(full_url.endswith(ext) for ext in ['.jpg', '.png', '.pdf', '.css', '.js']):
                    if full_url not in VISITED:
                        # Limit depth/breadth for this demo to avoid infinite loops or massive crawls
                        # For a real site restructure, we might want to be more thorough
                        # but let's stick to main nav items usually found in depth 1 or 2
                        get_page_content(full_url)
                        time.sleep(0.5) # Be polite

    except Exception as e:
        print(f"Error crawling {url}: {e}")

if __name__ == "__main__":
    get_page_content(START_URL)
    
    # Save to JSON
    with open("site_data.json", "w", encoding="utf-8") as f:
        json.dump(DATA, f, ensure_ascii=False, indent=2)
    
    print(f"Crawling complete. {len(DATA)} pages saved to site_data.json")
