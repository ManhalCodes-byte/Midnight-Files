
import sqlite3
import json
from pathlib import Path
from datetime import datetime


# ==================================================
# DATABASE LOCATION
# ==================================================

DATABASE_PATH = Path(__file__).resolve().parent / "nova_memory.db"


# ==================================================
# DATABASE CONNECTION
# ==================================================

def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


# ==================================================
# INITIALIZE DATABASE
# ==================================================

def initialize_database():

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                case_id TEXT NOT NULL,
                player_message TEXT NOT NULL,
                nova_response TEXT NOT NULL
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS case_memory (
                case_id TEXT PRIMARY KEY,
                evidence_collected TEXT NOT NULL,
                analysis_completed TEXT NOT NULL,
                last_updated TEXT NOT NULL
            )
        """)


# ==================================================
# SAVE CONVERSATION
# ==================================================

def save_conversation(case_id, player_message, nova_response):

    with get_connection() as connection:

        connection.execute("""
            INSERT INTO conversations (
                timestamp,
                case_id,
                player_message,
                nova_response
            )
            VALUES (?, ?, ?, ?)
        """, (
            datetime.now().isoformat(timespec="seconds"),
            case_id,
            player_message,
            nova_response
        ))


# ==================================================
# RETRIEVE RECENT CONVERSATIONS
# ==================================================

def get_recent_conversations(case_id, limit=10):

    with get_connection() as connection:

        rows = connection.execute("""
            SELECT timestamp, player_message, nova_response
            FROM conversations
            WHERE case_id = ?
            ORDER BY id DESC
            LIMIT ?
        """, (case_id, limit)).fetchall()

        return [dict(row) for row in reversed(rows)]


# ==================================================
# SAVE CASE PROGRESS
# ==================================================

def save_case_progress(
    case_id,
    evidence_collected,
    analysis_completed
):

    with get_connection() as connection:

        connection.execute("""
            INSERT INTO case_memory (
                case_id,
                evidence_collected,
                analysis_completed,
                last_updated
            )
            VALUES (?, ?, ?, ?)

            ON CONFLICT(case_id)
            DO UPDATE SET
                evidence_collected = excluded.evidence_collected,
                analysis_completed = excluded.analysis_completed,
                last_updated = excluded.last_updated
        """, (
            case_id,
            json.dumps(evidence_collected),
            json.dumps(analysis_completed),
            datetime.now().isoformat(timespec="seconds")
        ))


# ==================================================
# LOAD CASE PROGRESS
# ==================================================

def load_case_progress(case_id):

    with get_connection() as connection:

        row = connection.execute("""
            SELECT evidence_collected, analysis_completed
            FROM case_memory
            WHERE case_id = ?
        """, (case_id,)).fetchone()

        if row is None:
            return {
                "evidence_collected": [],
                "analysis_completed": []
            }

        return {
            "evidence_collected": json.loads(
                row["evidence_collected"]
            ),
            "analysis_completed": json.loads(
                row["analysis_completed"]
            )
        }


# ==================================================
# INITIALIZE ON IMPORT
# ==================================================

initialize_database()
