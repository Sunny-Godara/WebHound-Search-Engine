import sqlite3

conn = sqlite3.connect('database.sqlite')
cur = conn.cursor()

cur.executescript('''
           drop table if exists pages; 
           drop table if exists words;
           drop table if exists words_location; 

create table pages(
page_id integer primary key,
status integer,
url text unique);

create table words(
word_id integer primary key,
word text unique);

create table words_location(
word_id integer,
page_id  integer,
unique(word_id,page_id)
);




            ''')
