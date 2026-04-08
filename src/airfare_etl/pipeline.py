from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from pathlib import Path

from airfare_etl.config import get_settings
from airfare_etl.extract import extract_offers
from airfare_etl.load import ensure_storage, load_quotes, persist_raw_snapshot
from airfare_etl.transform import transform_offers


@dataclass(frozen=True)
class PipelineResult:
    rows_loaded: int
    raw_snapshot_path: Path
    database_path: Path


def run_pipeline(input_path: str | None = None, search_date: date | None = None) -> PipelineResult:
    settings = get_settings()
    ensure_storage(settings)

    effective_search_date = search_date or date.today()
    offers = extract_offers(input_path)
    quotes = transform_offers(offers, search_date=effective_search_date)
    raw_snapshot_path = persist_raw_snapshot(settings, offers, effective_search_date)
    rows_loaded = load_quotes(settings, quotes)

    return PipelineResult(
        rows_loaded=rows_loaded,
        raw_snapshot_path=raw_snapshot_path,
        database_path=settings.database_path,
    )
