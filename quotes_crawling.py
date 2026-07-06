import requests
import csv
import time
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://quotes.toscrape.com"

# 원하는 태그 선택
TAG = "love"

# 첫 페이지 URL
start_url = f"{BASE_URL}/tag/{TAG}/"

# 결과 저장 파일명
csv_filename = f"quotes_{TAG}.csv"

# 같은 저자 페이지를 여러 번 요청하지 않기 위한 캐시
author_cache = {}

headers = {
    "User-Agent": "Mozilla/5.0"
}


def get_author_info(author_url):
    """
    저자 상세 페이지에 들어가서
    생년월일과 출생지를 가져오는 함수
    """

    # 이미 방문한 저자라면 다시 요청하지 않고 저장된 값 사용
    if author_url in author_cache:
        return author_cache[author_url]

    req = requests.get(author_url, headers=headers)
    print("저자 페이지 요청:", author_url, req.status_code)

    soup = BeautifulSoup(req.text, "html.parser")

    birth_date_tag = soup.select_one("span.author-born-date")
    birth_place_tag = soup.select_one("span.author-born-location")

    birth_date = birth_date_tag.get_text(strip=True) if birth_date_tag else ""
    birth_place = birth_place_tag.get_text(strip=True) if birth_place_tag else ""

    author_cache[author_url] = {
        "birth_date": birth_date,
        "birth_place": birth_place
    }

    time.sleep(0.5)

    return author_cache[author_url]


def crawl_quotes():
    """
    선택한 태그의 전체 페이지를 돌면서
    명언, 저자, 생년월일, 출생지를 수집하는 함수
    """

    current_url = start_url
    results = []

    while current_url:
        print("현재 크롤링 중:", current_url)

        req = requests.get(current_url, headers=headers)
        print("상태코드:", req.status_code)

        soup = BeautifulSoup(req.text, "html.parser")

        quotes = soup.select("div.quote")
        print("찾은 명언 수:", len(quotes))

        for quote in quotes:
            text_tag = quote.select_one("span.text")
            author_tag = quote.select_one("small.author")
            author_link_tag = quote.select_one("a")

            quote_text = text_tag.get_text(strip=True) if text_tag else ""
            author_name = author_tag.get_text(strip=True) if author_tag else ""

            author_link = author_link_tag.get("href") if author_link_tag else ""
            author_url = urljoin(BASE_URL, author_link)

            author_info = get_author_info(author_url)

            results.append([
                quote_text,
                author_name,
                author_info["birth_date"],
                author_info["birth_place"],
                author_url
            ])

        next_button = soup.select_one("li.next a")

        if next_button:
            next_url = next_button.get("href")
            current_url = urljoin(BASE_URL, next_url)
            time.sleep(0.5)
        else:
            current_url = None

    return results


def save_to_csv(data):
    """
    크롤링한 데이터를 CSV 파일로 저장하는 함수
    """

    with open(csv_filename, "w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "명언 내용",
            "저자 이름",
            "저자 생년월일",
            "저자 출생지",
            "저자 페이지 URL"
        ])

        writer.writerows(data)

    print(f"{csv_filename} 저장 완료")


if __name__ == "__main__":
    data = crawl_quotes()
    save_to_csv(data)
    print("전체 수집 개수:", len(data))