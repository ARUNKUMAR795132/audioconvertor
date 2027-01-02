import csv
import sqlite3
from pathlib import Path

DB_PATH = Path("data/manipuri.db")
SCHEMA_PATH = Path("data/schema.sql")
CSV_PATH = Path("data/seed_words.csv")

def import_words():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))

    if CSV_PATH.exists():
        with open(CSV_PATH, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                cursor.execute(
                    """
                    INSERT OR IGNORE INTO words
                    (meitei_mayek, english_roman, tone, ipa, audio_url, verified)
                    VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    (
                        row.get("meitei_mayek", "").strip(),
                        row.get("english_roman", "").strip(),
                        row.get("tone") or None,
                        row.get("ipa") or None,
                        row.get("audio_url") or None,
                        int(row.get("verified") or 0),
                    ),
                )
        conn.commit()
        print("Seed words imported successfully.")

    conn.close()

if __name__ == "__main__":
    import_words()
