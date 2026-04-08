from __future__ import annotations

import json
from datetime import date
from pathlib import Path

from airfare_etl.models import RawOffer


def extract_offers(input_path: str | None = None) -> list[RawOffer]:
    if input_path:
        payload = json.loads(Path(input_path).read_text(encoding="utf-8"))
        return [RawOffer(**item) for item in payload]

    return _sample_offers()


def _sample_offers() -> list[RawOffer]:
    today = date.today().isoformat()
    return [
        RawOffer(
            origin="GRU",
            destination="LIS",
            departure_date=today,
            return_date=None,
            airline="TAP",
            price=4120.55,
            currency="BRL",
            stops=0,
            flight_number="TP88",
            source="sample-seed",
        ),
        RawOffer(
            origin="GIG",
            destination="MIA",
            departure_date=today,
            return_date=None,
            airline="American Airlines",
            price=3899.90,
            currency="BRL",
            stops=1,
            flight_number="AA906",
            source="sample-seed",
        ),
    ]
