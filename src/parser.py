import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Any

class ForumParser:
    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }

    def fetch_page(self, url: str) -> str:
        response = requests.get(url, headers=self.headers, timeout=10)
        response.raise_for_status()
        return response.text

    def parse_page(self, html_content: str) -> List[Dict[str, Any]]:
        soup = BeautifulSoup(html_content, "lxml")
        comments = []
        for div in soup.find_all("div", class_="comment"):
            try:
                comment_id = int(div.get("data-id"))
                author = div.find("span", class_="author")
                text = div.find("div", class_="text")
                comments.append({
                    "id": comment_id,
                    "name": author.get_text(strip=True) if author else "Unknown",
                    "message": str(text.decode_contents()) if text else ""
                })
            except (ValueError, TypeError, AttributeError):
                continue
        return comments

    def save_to_db(self, parsed_data: List[Dict[str, Any]], repository) -> None:
        for item in parsed_data:
            try:
                repository.add(item["id"], item["name"], item["message"])
            except Exception as e:
                print(f"Ошибка сохранения {item.get('id')}: {e}")