"""Grubhub scraper API: DataGuru Python SDK example.

Runs DataGuru's Grubhub APIs and prints the JSON they return:
  - Grubhub Restaurant Details: $0.0022 per successful request ($2.20 per 1,000)
  - Grubhub Restaurant Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py grubhub-restaurant-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def grubhub_restaurant_details(dg):
    """Grubhub Restaurant Details: Get a Grubhub restaurant from its URL, including cuisines, rating and rating breakdown, price level, address and coordinates, phone, delivery and pickup hours, fees and order minimum, the full menu with prices and photos, and recent customer reviews."""
    return dg.call(
        "grubhub-restaurant-details",
        restaurant_url="https://www.grubhub.com/restaurant/joes-pizza-the-greenwich-village-institution-124-fulton-st-new-york/1090397",
    )


def grubhub_restaurant_search(dg):
    """Grubhub Restaurant Search: Find Grubhub restaurants delivering to (or offering pickup near) a US address or coordinates, optionally for a cuisine, dish or name, with ratings, price level, cuisines, address, coordinates, distance, delivery time, fees and order minimum."""
    return dg.call(
        "grubhub-restaurant-search",
        query="pizza",
        address="New York, NY",
    )


EXAMPLES = {
    "grubhub-restaurant-details": grubhub_restaurant_details,
    "grubhub-restaurant-search": grubhub_restaurant_search,
}
DEFAULT = ['grubhub-restaurant-details', 'grubhub-restaurant-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
