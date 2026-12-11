# Grubhub Scraper API

Scrape Grubhub with a JSON API. This repo has working Python examples for DataGuru's Grubhub scraper APIs: Grubhub Restaurant Details and Grubhub Restaurant Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Grubhub APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Grubhub Restaurant Details](#grubhub-restaurant-details) | Get a Grubhub restaurant from its URL, including cuisines, rating and rating breakdown, price level, address and coordinates, phone, delivery and pickup hours, fees and order minimum, the full menu with prices and photos, and recent customer reviews. | $0.0022 | [https://dataguru.cc/apis/grubhub-restaurant-details/](https://dataguru.cc/apis/grubhub-restaurant-details/) |
| [Grubhub Restaurant Search](#grubhub-restaurant-search) | Find Grubhub restaurants delivering to (or offering pickup near) a US address or coordinates, optionally for a cuisine, dish or name, with ratings, price level, cuisines, address, coordinates, distance, delivery time, fees and order minimum. | $0.0012 | [https://dataguru.cc/apis/grubhub-restaurant-search/](https://dataguru.cc/apis/grubhub-restaurant-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/grubhub-scraper-api.git
cd grubhub-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py grubhub-restaurant-details
```

## Examples

Every example covers all 2 Grubhub APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O grubhub.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Grubhub Restaurant Details

Get a Grubhub restaurant from its URL, including cuisines, rating and rating breakdown, price level, address and coordinates, phone, delivery and pickup hours, fees and order minimum, the full menu with prices and photos, and recent customer reviews.

- Endpoint: `POST https://api.dataguru.cc/api/v1/grubhub/restaurants/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/grubhub-restaurant-details/
- Documentation: https://dataguru.cc/documentation/grubhub-restaurant-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `restaurant_url` | string | yes | Full Grubhub restaurant URL (e.g. https://www.grubhub.com/restaurant/joes-pizza-the-greenwich-village-institution-124-fulton-st-new-york/1090397). |

**Response fields:** `restaurant_id`, `name`, `url`, `brand_name`, `cuisines`, `rating`, `rating_count`, `rating_facets`, `price_level`, `address`, `latitude`, `longitude`, `phone`, `time_zone`, `open_now`, `open_for_delivery`, `open_for_pickup`, `offers_delivery`, `offers_pickup`, `delivery_hours`, `pickup_hours`, `delivery_time_minutes`, `pickup_time_minutes`, `delivery_fee`, `order_minimum`, `sales_tax_percent`, `accepts_cash`, `accepts_credit_card`, `grubhub_plus`, `is_new`, `alcohol_available`, `logo`, `images`, `menu_item_count`, `menu`, `review_count`, `reviews`, `time_taken`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/grubhub/restaurants/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"restaurant_url": "https://www.grubhub.com/restaurant/joes-pizza-the-greenwich-village-institution-124-fulton-st-new-york/1090397"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "restaurant_id": "1234567890",
  "name": "string",
  "url": "https://example.com/...",
  "brand_name": "string",
  "cuisines": [
    "string"
  ],
  "rating": 0.0,
  "rating_count": 0,
  "rating_facets": [
    {
      "name": "string",
      "positive_percent": 0.0,
      "responses": 0
    }
  ],
  "price_level": 0,
  "address": {
    "full": "string",
    "street": "string",
    "city": "string",
    "state": "string",
    "postal_code": "string",
    "country": "string"
  },
  "latitude": 0.0,
  "longitude": 0.0,
  "phone": "string",
  "time_zone": "string",
  "open_now": false,
  "open_for_delivery": false,
  "open_for_pickup": false,
  "offers_delivery": false,
  "offers_pickup": false,
  "delivery_hours": [
    {
      "day": "string",
      "open": "string",
      "close": "string"
    }
  ],
  "pickup_hours": [
    {
      "day": "string",
      "open": "string",
      "close": "string"
    }
  ],
  "delivery_time_minutes": {
    "min": 0,
    "max": 0
  },
  "pickup_time_minutes": {
    "min": 0,
    "max": 0
  },
  "delivery_fee": 0.0,
  "order_minimum": 0.0,
  "sales_tax_percent": 0.0,
  "accepts_cash": false,
  "accepts_credit_card": false,
  "grubhub_plus": false,
  "is_new": false,
  "alcohol_available": false,
  "logo": "string",
  "images": [
    "string"
  ],
  "menu_item_count": 0,
  "menu": [
    {
      "category_id": "1234567890",
      "name": "string",
      "description": "string",
      "items": [
        {
          "item_id": "1234567890",
          "name": "string",
          "description": "string",
          "price": 0.0,
          "max_price": 0.0,
          "currency": "USD",
          "popular": false,
          "available": false,
          "image": "string"
        }
      ]
    }
  ],
  "review_count": 0,
  "reviews": [
    {
      "review_id": "1234567890",
      "author": "string",
      "rating": 0,
      "date": "2026-01-01T12:00:00Z",
      "text": "string",
      "items_ordered": [
        "string"
      ],
      "reviewer_review_count": 0
    }
  ],
  "time_taken": 0.0,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Grubhub Restaurant Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Grubhub Restaurant Search

Find Grubhub restaurants delivering to (or offering pickup near) a US address or coordinates, optionally for a cuisine, dish or name, with ratings, price level, cuisines, address, coordinates, distance, delivery time, fees and order minimum.

- Endpoint: `POST https://api.dataguru.cc/api/v1/grubhub/restaurants/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/grubhub-restaurant-search/
- Documentation: https://dataguru.cc/documentation/grubhub-restaurant-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `address` | string | no | US street address, ZIP code or "City, ST" to search around, e.g. "New York, NY" or "60601". Not needed when latitude and longitude are given. |
| `latitude` | number | no | Latitude of the search point, e.g. 40.7128. Use together with longitude instead of an address. |
| `limit` | integer | no | Maximum number of restaurants to return (1-100). Default: `20`. |
| `longitude` | number | no | Longitude of the search point, e.g. -74.006. Use together with latitude instead of an address. |
| `order_method` | string | no | "delivery" for restaurants that deliver to the location, "pickup" for restaurants nearby offering pickup. Default: `delivery`. Allowed: `delivery`, `pickup`. |
| `query` | string | no | Optional cuisine, dish or restaurant name, e.g. "pizza", "sushi" or "tacos". Leave empty to list nearby restaurants. |

**Response fields:** `location`, `latitude`, `longitude`, `query`, `order_method`, `total_results`, `count`, `restaurants`, `time_taken`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/grubhub/restaurants/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "pizza", "address": "New York, NY"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "location": "string",
  "latitude": 0.0,
  "longitude": 0.0,
  "query": "string",
  "order_method": "delivery",
  "total_results": 0,
  "count": 0,
  "restaurants": [
    {
      "position": 0,
      "restaurant_id": "1234567890",
      "name": "string",
      "url": "https://example.com/...",
      "rating": 0.0,
      "rating_count": 0,
      "price_level": 0,
      "cuisines": [
        "string"
      ],
      "description": "string",
      "address": {
        "street": "string",
        "city": "string",
        "state": "string",
        "postal_code": "string"
      },
      "latitude": 0.0,
      "longitude": 0.0,
      "phone": "string",
      "distance_miles": 0.0,
      "delivery_time_minutes": {
        "min": 0,
        "max": 0
      },
      "pickup_time_minutes": 0,
      "delivery_fee": 0.0,
      "delivery_minimum": 0.0,
      "offers_delivery": false,
      "offers_pickup": false,
      "open_now": false,
      "next_open_at": "2026-01-01T12:00:00Z",
      "next_closed_at": "2026-01-01T12:00:00Z",
      "grubhub_plus": false,
      "coupons_available": false,
      "rating_facets": [
        {
          "name": "string",
          "positive_percent": 0.0,
          "responses": 0
        }
      ],
      "logo": "string",
      "image": "string",
      "time_zone": "string"
    }
  ],
  "time_taken": 0.0,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Grubhub Restaurant Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
