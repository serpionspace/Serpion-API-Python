# Serpion Python SDK (`serpion-python`)

Official Python wrapper for **[Serpion SERP Services](https://serpion.space)** — a high-concurrency, low-latency Google SERP & Web Data API with zero proxy or CAPTCHA maintenance.

Get **100 free credits** upon registration at [serpion.space](https://serpion.space).

## Installation

```bash
pip install -r requirements.txt
```

Clone this repository or copy `serpion.py` into your project:

```bash
git clone https://github.com/serpionspace/serpion-python.git
cd serpion-python
```

## Quick Start

```python
from serpion import SerpionClient

client = SerpionClient(api_key="srp_live_your_api_key")

# Organic Google Search
response = client.search(
    q="openai api",
    pages=1,
    gl="us",
    hl="en"
)

print(f"Latency: {response['latency_ms']}ms | Credits left: {response['credits_remaining']}")
for result in response["results"]:
    print(result["position"], result["title"], result["url"])
```

## Supported Endpoints

All endpoints under `/api/v1/` are natively supported:

* **Search & SERP:** `client.search()`, `client.serp()`, `client.ai_overview()`, `client.autocomplete()`
* **Verticals:** `client.images()`, `client.videos()`, `client.news()`, `client.shopping()`, `client.maps()`, `client.places()`, `client.reviews()`, `client.scholar()`, `client.patents()`
* **URL Tools:** `client.lens(url=...)`, `client.webpage(url=...)`, `client.resolve(url=...)`

## Documentation & Support

* **API Documentation:** [https://serpion.space/docs](https://serpion.space/docs)
* **Billing:** Supports instant, non-recurring on-chain crypto invoices (USDT, BTC, ETH, SOL, TRX, LTC).
