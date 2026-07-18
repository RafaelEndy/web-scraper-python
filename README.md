# Web Scraper Python

Este é um web scraper desenvolvido em Python para coletar dados de um catálogo de livros direto do HTML de um site.

O alvo é o [books.toscrape.com](https://books.toscrape.com), um site público criado especificamente para prática de web scraping — não é um site comercial real, então não há problema de termos de uso envolvido.

## O que o script faz

1. Acessa a primeira página do catálogo
2. Para cada livro, extrai:
   - título
   - preço
   - avaliação (1 a 5 estrelas)
   - disponibilidade em estoque
   - link do produto
3. Segue automaticamente para a próxima página (paginação) até acabarem as páginas
4. Salva tudo em `output/livros.csv`

## Como rodar

```bash
pip install -r requirements.txt
python src/scraper.py
```

## Estrutura

```
web-scraper-python/
├── src/
│   └── scraper.py       # script principal
├── output/               # gerado automaticamente ao rodar
├── .gitignore
└── requirements.txt
```

## Tecnologias

- **requests** — faz as requisições HTTP para baixar as páginas
- **BeautifulSoup** — faz o parsing do HTML e localiza os dados

## Boas práticas de scraping aplicadas

- **Delay entre requisições** (`DELAY_SECONDS`) — evita sobrecarregar o servidor, mesmo sendo um site feito para esse fim
- **User-Agent identificado** — a requisição se identifica, em vez de simular um navegador escondendo a origem
- **Tratamento de erro de rede** — se uma página falhar, o script avisa e para, em vez de quebrar sem explicação
- **Resolução de URL relativa a partir da página atual** — o site usa caminhos relativos diferentes dependendo de onde a página está, e o script trata isso corretamente

## Sobre usar isso em outro site

Esse scraper foi feito para a estrutura específica do books.toscrape.com. Para apontar para outro site, o HTML é diferente, então os seletores (`article.product_pod`, `.price_color`, etc.) precisariam ser ajustados para a estrutura daquele site — e, mais importante, é essencial checar o `robots.txt` e os termos de uso do site antes de fazer scraping nele.

## Possíveis evoluções

- Salvar também em formato Excel/JSON
- Adicionar filtro por categoria
- Rodar em paralelo (várias páginas ao mesmo tempo) para maior velocidade
