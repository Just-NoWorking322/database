# ```# БД: Создать файл collection.db и таблицу items (поля: id, title, description, name).
# # CRUD:
# # C: Добавить 2 любые записи в базу.
# # R: Вывести все записи из базы в консоль.
# # U: Изменить название одной из записей по её id.
# # D: Удалить одну запись по её id.
# v

# запушить в гитхаб```

import sqlite3
conn = sqlite3.connect('collection.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    name TEXT NOT NULL)
''')
conn.commit()


cursor.execute('''
INSERT INTO items (title, description, name) VALUES (?, ?, ?)''', ('AMANGELDI', 'works ios good', 'AMANGELDI'))
conn.commit()

cursor.execute('SELECT * FROM items')
items = cursor.fetchall()

for item in items:
    print(item)

cursor.execute('''
INSERT INTO items (title, description, name) VALUES (?, ?, ?)''', ('Another Item', 'work bad', 'YESSS'))
conn.commit()

cursor.execute('SELECT * FROM items')
items = cursor.fetchall()

for item in items:
    print(item)


cursor.execute('''UPDATE items SET name = ? WHERE id = ?''', ('Updated Item', 1))
conn.commit()

cursor.execute('''DELETE FROM items WHERE name = ?''', ('AMANGELDI',))
conn.commit()

conn.close()
