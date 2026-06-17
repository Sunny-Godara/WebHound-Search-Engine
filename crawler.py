from bs4 import BeautifulSoup as bs
import requests
from urllib.parse import urljoin
import time

import sqlite3
conn = sqlite3.connect('database.sqlite')
cur = conn.cursor()

not_visited = '0'

starting_url = input('Enter the url which you wish to crawl :')
if len(starting_url) > 0:
    cur.execute('INSERT OR IGNORE INTO pages(url,status) VALUES ( ?, ?)', (starting_url, not_visited))
    conn.commit()


while True:
    cur.execute('SELECT url, page_id FROM pages WHERE status = (?) LIMIT  1', (not_visited,))
    row = cur.fetchone()
    if row is None:
        print('There are no more links to crawl')
        break
    current_url = row[0]
    page_id = row[1]
    cur.execute("UPDATE pages SET status = ? WHERE url = ?",('1',current_url))
    
    headers = {'User-Agent': 'WebHound/1.0 (Student Project)'}

    fhandle = requests.get(current_url, headers = headers)
    parsed = bs(fhandle.text, 'html.parser')
    data = parsed.find_all(['p', 'h1', 'h2', 'h3', 'li', 'title'])


    for line in data:
        text = line.get_text().strip()
        clean_text = text.lower().split()
        for words in clean_text:
            cur.execute("INSERT OR IGNORE INTO words(word) VALUES (?)", (words,))
            cur.execute("SELECT word_id FROM words WHERE word = ?", (words,))
            word_id = cur.fetchone()[0]

            cur.execute("INSERT OR IGNORE INTO words_location(word_id, page_id) VALUES (?,?)", (word_id,page_id))

    links =parsed.find_all('a')
    href = list()
    for an in links:
        href.append(an.get('href'))

    for entries in href:
        if entries is None:
            continue
        final_entry = entries.split('#')[0]
        new_url = urljoin(current_url,final_entry)
        cur.execute("INSERT OR IGNORE INTO pages(url, status) VALUES (?,?)", (new_url, not_visited))

    conn.commit()
    time.sleep(2)
