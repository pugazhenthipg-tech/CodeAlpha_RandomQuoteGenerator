"""Initial quote collection used when the database is empty."""

from __future__ import annotations

import sqlite3

QUOTE_SEED: list[tuple[str, str]] = [
    (
        "The best way to get started is to quit talking and begin doing.",
        "Walt Disney",
    ),
    (
        "Success is not final; failure is not fatal: It is the courage to continue that counts.",
        "Winston Churchill",
    ),
    ("Don’t let yesterday take up too much of today.", "Will Rogers"),
    ("It’s not whether you get knocked down, it’s whether you get up.", "Vince Lombardi"),
    (
        "If you want to achieve greatness stop asking for permission.",
        "Anonymous",
    ),
    (
        "Push yourself, because no one else is going to do it for you.",
        "Unknown",
    ),
    ("Dream bigger. Do bigger.", "Unknown"),
    (
        "Don’t watch the clock; do what it does. Keep going.",
        "Sam Levenson",
    ),
    (
        "The harder you work for something, the greater you’ll feel when you achieve it.",
        "Unknown",
    ),
    ("Great things never come from comfort zones.", "Anonymous"),
    (
        "Success doesn’t just find you. You have to go out and get it.",
        "Unknown",
    ),
    ("Dream it. Wish it. Do it.", "Unknown"),
    (
        "Sometimes we’re tested not to show our weaknesses, but to discover our strengths.",
        "Unknown",
    ),
    (
        "The key to success is to focus on goals, not obstacles.",
        "Unknown",
    ),
    ("Believe you can and you’re halfway there.", "Theodore Roosevelt"),
    (
        "Act as if what you do makes a difference. It does.",
        "William James",
    ),
    (
        "When you have a dream, you’ve got to grab it and never let go.",
        "Carol Burnett",
    ),
    (
        "In the middle of every difficulty lies opportunity.",
        "Albert Einstein",
    ),
    ("Don’t wait for opportunity. Create it.", "George Bernard Shaw"),
    (
        "Keep your face always toward the sunshine—and shadows will fall behind you.",
        "Walt Whitman",
    ),
    ("Your limitation—it’s only your imagination.", "Unknown"),
    (
        "Hard work beats talent when talent doesn’t work hard.",
        "Tim Notke",
    ),
    (
        "Start where you are. Use what you have. Do what you can.",
        "Arthur Ashe",
    ),
    ("It always seems impossible until it’s done.", "Nelson Mandela"),
    (
        "Life is 10% what happens to us and 90% how we react to it.",
        "Charles R. Swindoll",
    ),
    (
        "Happiness is not something ready-made. It comes from your own actions.",
        "Dalai Lama",
    ),
    (
        "You don’t have to be great to start, but you have to start to be great.",
        "Zig Ziglar",
    ),
    (
        "Small steps in the right direction can turn out to be the biggest step of your life.",
        "Unknown",
    ),
]


def seed_quotes(connection: sqlite3.Connection) -> None:
    """Populate the quote collection once, on an empty database."""
    existing = connection.execute("SELECT COUNT(*) FROM quotes").fetchone()[0]
    if existing:
        return

    connection.executemany(
        "INSERT INTO quotes(text, author) VALUES (?, ?)",
        QUOTE_SEED,
    )
