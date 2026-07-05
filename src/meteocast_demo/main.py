"""Point d'entrée du projet démo meteocast.

Usage:
    meteocast-demo current [VILLE]
    meteocast-demo forecast [VILLE] [--days N]

Si la ville n'est pas passée en argument, elle est demandée à l'utilisateur.
"""

from __future__ import annotations

import argparse
import sys

from meteocast import get_current, get_forecast
from meteocast.errors import MeteocastError


def _ask_city(city: str | None) -> str:
    """Retourne la ville passée en argument, sinon la demande à l'utilisateur."""
    if city:
        return city
    city = input("Pour quelle ville ? ").strip()
    if not city:
        print("Aucune ville fournie.", file=sys.stderr)
        raise SystemExit(1)
    return city


def _show_current(city: str) -> None:
    weather = get_current(city)
    print(f"{weather.location} : {weather.temperature_c} °C, {weather.description}")


def _show_forecast(city: str, days: int) -> None:
    forecast = get_forecast(city, days=days)
    print(f"Prévisions pour {forecast.location} ({days} jours) :")
    for day in forecast.daily:
        print(
            f"  {day.date} : {day.temperature_min_c}–{day.temperature_max_c} °C, "
            f"{day.description}"
        )


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="meteocast-demo",
        description="Affiche la météo courante ou les prévisions via la lib meteocast.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_current = sub.add_parser("current", help="Météo courante d'une ville.")
    p_current.add_argument("city", nargs="?", help="Nom de la ville.")

    p_forecast = sub.add_parser("forecast", help="Prévisions d'une ville.")
    p_forecast.add_argument("city", nargs="?", help="Nom de la ville.")
    p_forecast.add_argument(
        "--days", type=int, default=5, help="Nombre de jours (défaut : 5)."
    )

    return parser


def main(argv: list[str] | None = None) -> None:
    args = _build_parser().parse_args(argv)
    city = _ask_city(args.city)

    try:
        if args.command == "current":
            _show_current(city)
        elif args.command == "forecast":
            _show_forecast(city, args.days)
    except MeteocastError as exc:
        print(f"meteocast : {exc}", file=sys.stderr)
        raise SystemExit(2)


if __name__ == "__main__":
    main()
