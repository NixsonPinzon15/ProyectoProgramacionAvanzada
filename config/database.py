# config/database.py
import sqlite3
import os

def get_connection():
    return sqlite3.connect("postal_ch.db")

def setup_database():
    conn = get_connection()
    cursor = conn.cursor()

    # Crear tabla dolls
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS dolls (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        edad INTEGER NOT NULL,
        estado TEXT NOT NULL,
        cartas_escritas INTEGER NOT NULL
    )
    """)

    # Crear tabla clients
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS clients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        ciudad TEXT NOT NULL,
        motivo TEXT NOT NULL,
        contacto TEXT NOT NULL
    )
    """)

    # Crear tabla letters
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS letters (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cliente_id INTEGER NOT NULL,
        doll_id INTEGER NOT NULL,
        fecha TEXT NOT NULL,
        estado TEXT NOT NULL,
        contenido TEXT NOT NULL,
        FOREIGN KEY(cliente_id) REFERENCES clients(id),
        FOREIGN KEY(doll_id) REFERENCES dolls(id)
    )
    """)

    conn.commit()
    conn.close()
