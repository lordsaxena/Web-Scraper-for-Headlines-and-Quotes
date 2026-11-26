import requests
from bs4 import BeautifulSoup
headers={"User-Agent":"Mozilla/5.0 (student project scraper)"}
def get_soup(url):
    try:
        res=requests.get(url,headers=headers,timeout=10)
        res.raise_for_status()
        return BeautifulSoup(res.text,"html.parser")
    except requests.RequestException as e:
        print("Could not fetch the page:",e)
        return None
def scrape_quotes(pages=2):
    results=[]
    for page in range(1,pages+1):
        soup=get_soup(f"https://quotes.toscrape.com/page/{page}/")
        if soup is None:
            break
        for box in soup.select("div.quote"):
            text=box.select_one("span.text").get_text(strip=True)
            author=box.select_one("small.author").get_text(strip=True)
            results.append(f"{text} - {author}")
    return results
def scrape_headlines(limit=20):
    soup=get_soup("https://news.ycombinator.com/")
    if soup is None:
        return []
    links=soup.select("span.titleline > a")
    return [a.get_text(strip=True) for a in links[:limit]]
def save(lines,filename):
    with open(filename,"w",encoding="utf-8") as f:
        for i,line in enumerate(lines,1):
            f.write(f"{i}. {line}\n")
    print(f"Saved {len(lines)} items to {filename}")
def main():
    print("1. Scrape quotes\n2. Scrape tech headlines")
    choice=input("Choose: ").strip()
    if choice=="1":
        data=scrape_quotes()
        name="quotes.txt"
    elif choice=="2":
        data=scrape_headlines()
        name="headlines.txt"
    else:
        print("Invalid option.")
        return
    if not data:
        print("Nothing was scraped.")
        return
    for line in data[:5]:
        print("-",line)
    save(data,name)
main()
