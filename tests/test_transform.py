import unittest
from datetime import date, datetime
from decimal import Decimal

from airfare_etl.models import RawOffer
from airfare_etl.transform import transform_offers


class TransformOffersTestCase(unittest.TestCase):
    def test_transform_offers_normalizes_fields(self) -> None:
        offers = [
            RawOffer(
                origin=" gru ",
                destination=" lis ",
                departure_date="2026-06-10",
                return_date="2026-06-20",
                airline=" TAP ",
                price="4120.55",
                currency=" brl ",
                stops=0,
                flight_number=" tp88 ",
                source=" partner-api ",
            )
        ]

        transformed = transform_offers(
            offers,
            search_date=date(2026, 4, 8),
            collected_at=datetime(2026, 4, 8, 10, 0, 0),
        )

        quote = transformed[0]
        self.assertEqual(quote.origin, "GRU")
        self.assertEqual(quote.destination, "LIS")
        self.assertEqual(quote.departure_date, date(2026, 6, 10))
        self.assertEqual(quote.return_date, date(2026, 6, 20))
        self.assertEqual(quote.currency, "BRL")
        self.assertEqual(quote.flight_number, "TP88")
        self.assertEqual(quote.price, Decimal("4120.55"))


if __name__ == "__main__":
    unittest.main()
