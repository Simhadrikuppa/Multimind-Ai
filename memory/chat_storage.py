
import sqlite3
import json
from pathlib import Path


# Database file location
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "multimind_chats.db"


# Create database and tables
def init_db():

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chats (
            chat_name TEXT PRIMARY KEY
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            chat_name TEXT,
            role TEXT,
            content TEXT,
            details TEXT,
            FOREIGN KEY (chat_name)
                REFERENCES chats(chat_name)
        )
    """)

    connection.commit()
    connection.close()


# Save a conversation
def save_chat(chat_name, messages):

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute(
        "INSERT OR IGNORE INTO chats (chat_name) VALUES (?)",
        (chat_name,)
    )

    # Replace old messages with updated conversation
    cursor.execute(
        "DELETE FROM messages WHERE chat_name = ?",
        (chat_name,)
    )

    for message in messages:

        details = message.get("details")

        details_json = json.dumps(details) if details else None

        cursor.execute("""
            INSERT INTO messages
            (chat_name, role, content, details)
            VALUES (?, ?, ?, ?)
        """, (
            chat_name,
            message["role"],
            message["content"],
            details_json
        ))

    connection.commit()
    connection.close()


# Load all saved conversations
def load_chats():

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute("SELECT chat_name FROM chats")

    chat_names = cursor.fetchall()

    chats = {}

    for row in chat_names:

        chat_name = row[0]

        cursor.execute("""
            SELECT role, content, details
            FROM messages
            WHERE chat_name = ?
            ORDER BY id
        """, (chat_name,))

        rows = cursor.fetchall()

        chats[chat_name] = []

        for role, content, details in rows:

            message = {
                "role": role,
                "content": content
            }

            if details:
                message["details"] = json.loads(details)

            chats[chat_name].append(message)

    connection.close()

    return chats
