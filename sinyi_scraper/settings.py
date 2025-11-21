# Scrapy settings for sinyi_scraper project

BOT_NAME = 'sinyi_scraper'

SPIDER_MODULES = ['sinyi_scraper.spiders']
NEWSPIDER_MODULE = 'sinyi_scraper.spiders'

# Obey robots.txt rules
ROBOTSTXT_OBEY = False

# Configure maximum concurrent requests
CONCURRENT_REQUESTS = 1

# Configure a delay for requests for the same website
DOWNLOAD_DELAY = 2

# Disable cookies (enabled by default)
COOKIES_ENABLED = False

# Override the default request headers:
DEFAULT_REQUEST_HEADERS = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Language': 'zh-TW,zh;q=0.9,en-US;q=0.8,en;q=0.7',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
}

# Enable or disable downloader middlewares
DOWNLOADER_MIDDLEWARES = {
    'sinyi_scraper.middlewares.BandwidthMonitorMiddleware': 543,
}

# Configure item pipelines
ITEM_PIPELINES = {
    'sinyi_scraper.pipelines.SinyiScraperPipeline': 300,
}

# Set settings whose default value is deprecated to a future-proof value
REQUEST_FINGERPRINTER_IMPLEMENTATION = '2.7'
TWISTED_REACTOR = 'twisted.internet.asyncioreactor.AsyncioSelectorReactor'
FEED_EXPORT_ENCODING = 'utf-8'

# Decodo Proxy Configuration (uncomment to use)
# PROXY_ENABLED = True
# PROXY_URL = 'http://username:password@gate.decodo.com:7000'
