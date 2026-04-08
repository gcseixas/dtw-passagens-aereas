from __future__ import annotations

import argparse
from datetime import date

from airfare_etl.pipeline import run_pipeline


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="airfare-etl",
        description="Executa o pipeline ETL de histórico de passagens aéreas.",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    run_parser = subparsers.add_parser("run", help="Executa o ETL.")
    run_parser.add_argument("--input", help="Caminho para um arquivo JSON com ofertas.", default=None)
    run_parser.add_argument(
        "--search-date",
        help="Data de referência da busca no formato YYYY-MM-DD.",
        default=None,
    )

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "run":
        search_date = date.fromisoformat(args.search_date) if args.search_date else None
        result = run_pipeline(input_path=args.input, search_date=search_date)
        print(f"Linhas carregadas: {result.rows_loaded}")
        print(f"Snapshot bruto: {result.raw_snapshot_path}")
        print(f"Banco SQLite: {result.database_path}")


if __name__ == "__main__":
    main()
