# Real Estate Scraping Cost Estimator

## Purpose

This project helps estimate the bandwidth costs and optimal pricing plan when scraping real estate listings from **Rakuya** (樂屋網) using **Decodo residential proxies**. By measuring actual data transfer sizes and item counts, you can make informed decisions about which Decodo proxy plan to purchase before committing to a full-scale scraping operation.

## Why This Tool?

When planning to scrape thousands of property listings, you need to know:
- **How much data** will be transferred?
- **What will it cost** using residential proxies?
- **Which pricing plan** is most cost-effective?

This tool answers these questions by:
1. Fetching real item counts from Rakuya's API (21 cities)
2. Measuring the actual size of a sample property listing
3. Calculating total bandwidth requirements
4. Recommending the optimal Decodo proxy plan

## Repository Overview

```
pricing-test-bot/
├── sinyi_scraper/              # Scrapy project
│   ├── spiders/
│   │   ├── __init__.py         # Sinyi spider (legacy)
│   │   └── rakuya.py           # Rakuya spider (main)
│   ├── middlewares.py          # Bandwidth monitoring & cost calculation
│   ├── pipelines.py            # Data processing pipeline
│   └── settings.py             # Scrapy configuration
├── scrapy.cfg                  # Scrapy project config
├── pyproject.toml              # UV project dependencies
└── cost_analysis_report.txt    # Generated cost report (after running)
```

## Key Features

- **Accurate Item Counting**: Uses Rakuya's API to get exact listing counts per city
- **Real Bandwidth Measurement**: Fetches a sample item to measure actual data size
- **Cost Estimation**: Calculates costs across all Decodo pricing tiers
- **Plan Recommendation**: Suggests the most cost-effective plan
- **Report Generation**: Saves detailed analysis to `cost_analysis_report.txt`

## Prerequisites

- **Python 3.8+**
- **uv** (Python package manager)
- Internet connection

## Setup

### 1. Install UV

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. Install Dependencies

```bash
uv init
uv add scrapy
```

## Usage

### Rakuya Cost Estimation (Recommended)

Run the Rakuya spider to estimate costs for scraping all cities:

```bash
uv run scrapy crawl rakuya
```

**What happens:**
1. Fetches item counts for cities 0-20 via Rakuya's API
2. Downloads one sample property listing to measure size
3. Calculates: `Total Bandwidth = Item Count × Sample Size`
4. Estimates costs for each Decodo pricing tier
5. Recommends the optimal plan
6. Saves report to `cost_analysis_report.txt`

### Sinyi Cost Estimation (Legacy)

For Sinyi real estate website:

```bash
uv run scrapy crawl sinyi
```

This estimates costs for a hypothetical scenario of 105,000 items (21 cities × 5,000 items).

## Understanding the Output

### Console Output

Look for these sections in the terminal:

```
================================================================================
BANDWIDTH USAGE REPORT
================================================================================
Timestamp: 2025-11-21T16:30:00
Spider: rakuya
Requests sent: 22
Responses received: 22
Total bandwidth (this run): 1,234,567 bytes (1.1765 MB / 0.0011 GB)

================================================================================
COST ESTIMATION (Decodo Residential Proxies)
================================================================================
Total items found across all cities: 8,234
Measured sample item size: 156,789 bytes (0.000146 GB)
Estimated Total Bandwidth: 1.2023 GB
----------------------------------------
Pay as you go ($3.5/GB): $4.21
2 GB plan ($1.5/GB): $1.80
8 GB plan ($1.375/GB): $1.65
...
================================================================================
RECOMMENDATION: Based on estimated usage of 1.20 GB
You should buy the: 2 GB plan
================================================================================
```

### Generated Report

Check `cost_analysis_report.txt` for a saved copy of the analysis.

## Decodo Pricing Reference

Based on the **RESI50** discount code (50% off):

| Plan | Price/GB | Best For |
|------|----------|----------|
| Pay as you go | $3.50 | Testing/one-time use |
| 2 GB | $1.50 | Small projects (<2GB) |
| 8 GB | $1.375 | Medium projects |
| 25 GB | $1.30 | Large projects |
| 50 GB | $1.225 | Very large projects |
| 100 GB | $1.125 | Enterprise |
| 250 GB | $1.00 | Enterprise+ |

💡 **Tip**: Always use the discount code **RESI50** for 50% off!

## How It Works

### 1. Rakuya Spider (`rakuya.py`)

```python
# Fetches counts via API
https://www.rakuya.com.tw/sell-search/api/search-item/count?city={0-20}

# Fetches sample item for size measurement
https://www.rakuya.com.tw/sell_item/info?ehid=035895325363722
```

### 2. Bandwidth Monitor Middleware (`middlewares.py`)

- Tracks all HTTP request/response sizes
- Calculates total bytes sent and received
- Aggregates item counts from spider
- Computes cost estimates for all pricing tiers
- Generates recommendations

### 3. Cost Calculation Formula

```
Total Bandwidth (GB) = Total Items × Sample Item Size (GB)
Cost = Total Bandwidth × Price per GB
```

## Customization

### Change Cities to Scrape

Edit `rakuya.py`:

```python
def start_requests(self):
    for city_id in range(21):  # Change range here
        url = f'https://www.rakuya.com.tw/sell-search/api/search-item/count?city={city_id}'
        yield scrapy.Request(url, callback=self.parse, meta={'city_id': city_id})
```

### Use Different Sample Item

Edit `rakuya.py`:

```python
def start_requests(self):
    sample_url = 'https://www.rakuya.com.tw/sell_item/info?ehid=YOUR_ITEM_ID'
    yield scrapy.Request(sample_url, callback=self.parse_item)
```

### Enable Decodo Proxy (for actual scraping)

Edit `settings.py`:

```python
# Uncomment and configure:
PROXY_ENABLED = True
PROXY_URL = 'http://username:password@gate.decodo.com:7000'
```

## Troubleshooting

### "uv: command not found"

Install UV:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### "No sample item fetched"

The spider will fall back to assuming 150KB per item. Check your internet connection or try a different sample URL.

### API returns 0 items

Verify the city ID is valid (0-20) and the API endpoint is accessible.

## Next Steps

After running the cost estimation:

1. **Review** `cost_analysis_report.txt`
2. **Purchase** the recommended Decodo plan with code **RESI50**
3. **Configure** proxy settings in `settings.py`
4. **Implement** your full scraping logic
5. **Monitor** actual bandwidth usage vs. estimates

## License

MIT

## Disclaimer

This tool is for cost estimation purposes only. Always respect website terms of service and robots.txt when scraping. Use residential proxies ethically and legally.
