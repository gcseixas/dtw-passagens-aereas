from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal


@dataclass(frozen=True)
class RawOffer:
    origin: str
    destination: str
    departure_date: str
    return_date: str | None
    airline: str
    price: float | int | str
    currency: str
    stops: int
    flight_number: str | None
    source: str


@dataclass(frozen=True)
class FareQuote:
    search_date: date
    collected_at: datetime
    origin: str
    destination: str
    departure_date: date
    return_date: date | None
    airline: str
    price: Decimal
    currency: str
    stops: int
    flight_number: str | None
    source: str
