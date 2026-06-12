import sqlite3


connection = sqlite3.connect('database/clinica.db')


with open('database/schema.sql', 'r', encoding='utf-8') as file:
    connection.executescript(file.read())


connection.commit()
connection.close()

print('Base de datos creada correctamente')