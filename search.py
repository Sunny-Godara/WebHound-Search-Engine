import sqlite3
import sys
ranking = dict()
conn= sqlite3.connect('database.sqlite')
cur = conn.cursor()

search = input('Search :')
print('========================================')
if len(search)<1:
    print('Please enter a value in he search bar')
    print('========================================')
    sys.exit()
else:
    print('we are looking through our database....')
    print('========================================')

words = search.strip().lower().split()

for word in words:
    cur.execute('SELECT word_id FROM words WHERE word = ?',(word,))
    word_id_row = cur.fetchone()
    if word_id_row is None:
        continue
    word_id = word_id_row[0]
    cur.execute('SELECT page_id FROM words_location WHERE word_id = ?', (word_id,))
    page_id_row = cur.fetchall()
    for page_id in page_id_row:
        cur.execute('SELECT url FROM pages WHERE page_id =?',(page_id[0],))
        page = cur.fetchone()[0]
        ranking[page] = ranking.get(page, 0) + 1
if len(ranking) < 1:
    print('It is not present in our database, we are sorry')
else:
    sorted_list = sorted(ranking , key = ranking.get , reverse = True)
    if len(sorted_list) < 5:
        for item in sorted_list:
            print(item)
    else:
        for item in range(5):
            print(sorted_list[item])
            print('========================================')
