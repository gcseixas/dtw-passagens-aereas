from __future__ import annotations

import json
import sqlite3
from dataclasses import asdict
from datetime import date
from pathlib import Path

from airfare_etl.config import Settings
from airfare_etl.models import FareQuote, RawOffer


def ensure_storage(settings: Settings) -> None:
    settings.raw_dir.mkdir(parents=True, exist_ok=True)
    settings.processed_dir.mkdir(parents=True, exist_ok=True)


def persist_raw_snapshot(settings: Settings, offers: list[RawOffer], search_date: date) -> Path:
    snapshot_path = settings.raw_dir / f"offers_{search_date.isoformat()}.json"
    payload = [asdict(offer) for offer in offers]
    snapshot_path.write_text(
        json.dumps(payload, ensure_ascii=True, indent=2),
        encoding="utf-8",
    )
    return snapshot_path


def load_quotes(settings: Settings, quotes: list[FareQuote]) -> int:
    ensure_storage(settings)

    with sqlite3.connect(settings.database_path) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS fare_quotes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                search_date TEXT NOT NULL,
                collected_at TEXT NOT NULL,
                origin TEXT NOT NULL,
                destination TEXT NOT NULL,
                departure_date TEXT NOT NULL,
                return_date TEXT,
                airline TEXT NOT NULL,
                price TEXT NOT NULL,
                currency TEXT NOT NULL,
                stops INTEGER NOT NULL,
                flight_number TEXT,
                source TEXT NOT NULL
            )
            """
        )

        connection.executemany(
            """
            INSERT INTO fare_quotes (
                search_date,
                collected_at,
                origin,
                destination,
                departure_date,
                return_date,
                airline,
                price,
                currency,
                stops,
                flight_number,
                source
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            [
                (
                    quote.search_date.isoformat(),
                    quote.collected_at.isoformat(),
                    quote.origin,
                    quote.destination,
                    quote.departure_date.isoformat(),
                    quote.return_date.isoformat() if quote.return_date else None,
                    quote.airline,
                    str(quote.price),
                    quote.currency,
                    quote.stops,
                    quote.flight_number,
                    quote.source,
                )
                for quote in quotes
            ],
        )
        connection.commit()

    return len(quotes)
