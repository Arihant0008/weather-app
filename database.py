import sqlite3
import os

DB_NAME = "weather.db"

def init_db():
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS favorites (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city TEXT UNIQUE NOT NULL
            )
        """)
        conn.commit()
    except Exception as e:
        print(f"Database error: {e}")
    finally:
        if 'conn' in locals():
            conn.close()

def add_favorite(city: str) -> bool:
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO favorites (city) VALUES (?)", (city.title(),))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    except Exception as e:
        print(f"Error adding favorite: {e}")
        return False
    finally:
        if 'conn' in locals():
            conn.close()

def remove_favorite(city: str) -> bool:
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM favorites WHERE city = ?", (city.title(),))
        rows = cursor.rowcount
        conn.commit()
        return rows > 0
    except Exception as e:
        print(f"Error removing favorite: {e}")
        return False
    finally:
        if 'conn' in locals():
            conn.close()

def get_favorites() -> list[str]:
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("SELECT city FROM favorites")
        cities = [row[0] for row in cursor.fetchall()]
        return cities
    except Exception as e:
        print(f"Error fetching favorites: {e}")
        return []
    finally:
        if 'conn' in locals():
            conn.close()
