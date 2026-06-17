WebHound: A Custom Web Crawler & Search Engine 🕷️🔍

WebHound is a fully functional, custom-built web crawler and search engine indexer written from scratch in Python. It navigates hyperlinked networks (such as Wikipedia), parses textual content, normalizes web URLs, and structures index data inside a local relational SQLite database for real-time, highly-efficient search querying.

Developed as a deep-dive exploration into system design, relational database indexing, network protocols, and programmatic data cleaning.

🚀 Key Features

Strict HTTP Parser Compliance: Implements a cleanly configured User-Agent header structure to satisfy strict security validations in modern HTTP engines (such as Python 3.14).

Robust URL Normalization: Mitigates the classic "Anchor Trap" bug by dynamically splitting and sanitizing anchor fragments (#) to prevent redundant crawls and result-set flooding.

Fault-Tolerant Parsing: Features defensive programming logic (such as safety checks for empty <a name="..."> attributes) to shield the execution loop from NoneType parser crashes.

Relational Database Indexing: Automatically records crawling progress, word frequencies, and semantic locations within a localized SQLite schema.

Instant Keyword Querying: Maps user keywords directly to stored indices using optimized relational joins.

📊 Relational Database Schema

WebHound models web indices inside database.sqlite across three primary tables:

pages: Tracks the crawling frontier, logging unique URLs and visit statuses ($0$ for unvisited, $1$ for visited).

words: Maintains a unique vocabulary index of crawled terms.

words_location: Maps which words appear on which pages to establish location markers.

    ┌────────────────┐                ┌────────────────┐
    │     pages      │                │     words      │
    ├────────────────┤                ├────────────────┤
    │ PK  page_id    │                │ PK  word_id    │
    │     url        │                │     word       │
    │     status     │                └───────┬────────┘
    └───────┬────────┘                        │
            │ 1                               │ 1
            │                                 │
            │           ┌────────────────┐    │
            └──────────►│ words_location │◄───┘
                      N ├────────────────┤ N
                        │ FK  word_id    │
                        │ FK  page_id    │
                        └────────────────┘


🛠️ Tech Stack & Dependencies

Language: Python (optimized for Python 3.14+)

Libraries:

BeautifulSoup4 (HTML parsing)

Requests (Network transactions & HTTP requests)

sqlite3 (Database operations)

urllib.parse (URL resolution)

💻 Installation & Getting Started

Follow these steps to set up and run WebHound locally on your machine.

1. Clone or Download the Project

Ensure all scripts are located in a clean directory:

search_engine_project/
├── crawler.py
├── search.py
├── setup_db.py
└── README.md


2. Install Required Dependencies

Ensure you have the required parser and request libraries installed:

pip install beautifulsoup4 requests


3. Initialize the Database

Run the setup script to construct your fresh database tables:

python3 setup_db.py


4. Unleash the Crawler

Start the crawling loop. When prompted, enter a starting seed URL (e.g., a Wikipedia page):

python3 crawler.py


Note: You can interrupt the crawler at any time with Ctrl + C; its current progress and indexed state are safely preserved in the database.

5. Run Search Queries

Query your freshly indexed database directly via your terminal:

python3 search.py

