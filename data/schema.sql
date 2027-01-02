-- Meitei Mayek / English -> Manipuri audio database schema
-- Run this on first startup to create tables

CREATE TABLE IF NOT EXISTS words (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    meitei_mayek  TEXT    NOT NULL,              -- e.g. ꯃꯩꯇꯩ
    english_roman TEXT    NOT NULL,              -- e.g. Meitei
    tone          TEXT    DEFAULT NULL,          -- falling / level / rising
    ipa           TEXT    DEFAULT NULL,          -- optional IPA annotation
    audio_url     TEXT    DEFAULT NULL,          -- /audio/meitei.mp3
    verified      INTEGER NOT NULL DEFAULT 0,    -- 1 = manually proofread
    created_at    TEXT    NOT NULL DEFAULT (datetime('now')),
    updated_at    TEXT    NOT NULL DEFAULT (datetime('now')),
    UNIQUE (meitei_mayek, english_roman)
);

-- Fast lookup by English input
CREATE INDEX IF NOT EXISTS idx_words_english ON words (english_roman);

-- Fast lookup by Meitei Mayek input
CREATE INDEX IF NOT EXISTS idx_words_mayek ON words (meitei_mayek);

-- Fast lookup of unverified words (for proofreading workflow)
CREATE INDEX IF NOT EXISTS idx_words_verified ON words (verified);
