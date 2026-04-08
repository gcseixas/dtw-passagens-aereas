from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal

from airfare_etl.models import FareQuote, RawOffer


def transform_offers(
    offers: list[RawOffer],
    *,
    search_date: date | None = None,
    collected_at: datetime | None = None,
) -> list[FareQuote]:
    effective_search_date = search_date or date.today()
    effective_collected_at = collected_at or datetime.now().astimezone().replace(microsecond=0)

    return [
        FareQuote(
            search_date=effective_search_date,
            collected_at=effective_collected_at,
            origin=offer.origin.strip().upper(),
            destination=offer.destination.strip().upper(),
            departure_date=date.fromisoformat(offer.departure_date),
            return_date=date.fromisoformat(offer.return_date) if offer.return_date else None,
            airline=offer.airline.strip(),
            price=Decimal(str(offer.price)),
            currency=offer.currency.strip().upper(),
            stops=int(offer.stops),
            flight_number=offer.flight_number.strip().upper() if offer.flight_number else None,
            source=offer.source.strip(),
        )
        for offer in offers
    ]
