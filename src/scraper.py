"""
Web Scraper - coleta dados de livros do site books.toscrape.com (um site
publico, feito especificamente para pratica de web scraping) e exporta
tudo para um CSV.

Percorre todas as paginas do catalogo, extraindo titulo, preco, avaliacao
(1 a 5 estrelas) e disponibilidade de cada livro.

Uso: python src/scraper.py
Saida: output/livros.csv
"""

import csv
import os
import time

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/"
START_URL = "https://books.toscrape.com/catalogue/page-1.html"
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "output")
OUTPUT_CSV = os.path.join(OUTPUT_DIR, "livros.csv")

# Delay entre requisicoes, para nao sobrecarregar o servidor (boa pratica
# de scraping etico, mesmo em um site feito para pratica).
DELAY_SECONDS = 1.0

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; PortfolioScraper/1.0; +https://github.com/RafaelEndy)"
}

RATING_WORDS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def fetch_page(url: str) -> BeautifulSoup | None:
    """Baixa uma pagina e retorna seu HTML parseado. Retorna None se falhar."""
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        return BeautifulSoup(response.text, "html.parser")
    except requests.RequestException as error:
        print(f"Erro ao acessar '{url}': {error}")
        return None


def parse_books(soup: BeautifulSoup, page_url: str) -> list[dict]:
    """Extrai os dados de todos os livros presentes em uma pagina."""
    books = []

    for article in soup.select("article.product_pod"):
        title = article.h3.a["title"].strip()

        price_text = article.select_one(".price_color").get_text(strip=True)
        price = price_text.replace("£", "").replace("Â", "").strip()

        rating_classes = article.select_one(".star-rating")["class"]
        rating_word = next((c for c in rating_classes if c in RATING_WORDS), None)
        rating = RATING_WORDS.get(rating_word, 0)

        availability = article.select_one(".availability").get_text(strip=True)

        relative_url = article.h3.a["href"]
        # Resolve a URL relativa em cima da pagina atual (nao de uma base
        # fixa), pois o site usa caminhos relativos diferentes dependendo
        # de onde a pagina esta (raiz vs. dentro de /catalogue/).
        book_url = requests.compat.urljoin(page_url, relative_url)

        books.append(
            {
                "titulo": title,
                "preco_libras": price,
                "avaliacao_estrelas": rating,
                "disponibilidade": availability,
                "url": book_url,
            }
        )

    return books


def get_next_page_url(soup: BeautifulSoup, current_url: str) -> str | None:
    """Retorna a URL absoluta da proxima pagina, ou None se for a ultima."""
    next_link = soup.select_one("li.next a")
    if next_link is None:
        return None
    return requests.compat.urljoin(current_url, next_link["href"])


def scrape_all_books(start_url: str, max_pages: int | None = None) -> list[dict]:
    """
    Percorre o catalogo inteiro (ou ate max_pages, se informado),
    acumulando os livros de cada pagina.
    """
    all_books = []
    current_url = start_url
    page_number = 1

    while current_url:
        print(f"Coletando pagina {page_number}: {current_url}")
        soup = fetch_page(current_url)

        if soup is None:
            break

        books = parse_books(soup, current_url)
        all_books.extend(books)
        print(f"  {len(books)} livros encontrados nesta pagina.")

        if max_pages is not None and page_number >= max_pages:
            break

        current_url = get_next_page_url(soup, current_url)
        page_number += 1

        if current_url:
            time.sleep(DELAY_SECONDS)

    return all_books


def save_to_csv(books: list[dict], path: str) -> None:
    """Salva a lista de livros em um arquivo CSV."""
    if not books:
        print("Nenhum livro para salvar.")
        return

    with open(path, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=books[0].keys())
        writer.writeheader()
        writer.writerows(books)


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print("Iniciando coleta de dados...\n")
    books = scrape_all_books(START_URL)

    print(f"\nTotal de livros coletados: {len(books)}")

    save_to_csv(books, OUTPUT_CSV)
    print(f"Dados salvos em: {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
