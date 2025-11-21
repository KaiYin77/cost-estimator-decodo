import scrapy
import re
import json

class RakuyaSpider(scrapy.Spider):
    name = 'rakuya'
    allowed_domains = ['rakuya.com.tw']
    
    def __init__(self, *args, **kwargs):
        super(RakuyaSpider, self).__init__(*args, **kwargs)
        self.total_items_across_cities = 0
        self.item_page_size = 0
        self.item_fetched = False

    def start_requests(self):
        # 1. Fetch a specific sample item for size measurement
        sample_url = 'https://www.rakuya.com.tw/sell_item/info?ehid=035895325363722&from=list_regular'
        yield scrapy.Request(sample_url, callback=self.parse_item)

        # 2. Generate requests for cities 0 to 20 using the API for counts
        for city_id in range(21):
            url = f'https://www.rakuya.com.tw/sell-search/api/search-item/count?city={city_id}'
            yield scrapy.Request(url, callback=self.parse, meta={'city_id': city_id})

    def parse(self, response):
        city_id = response.meta['city_id']
        
        try:
            data = json.loads(response.text)
            total_items = data.get('data', {}).get('count', 0)
        except json.JSONDecodeError:
            self.logger.error(f"Failed to parse JSON for city {city_id}")
            total_items = 0
            
        self.total_items_across_cities += total_items
        self.logger.info(f"City {city_id}: Found {total_items} items (via API)")
        
        yield {
            'city_id': city_id,
            'url': response.url,
            'total_items': total_items,
        }

    def parse_list_for_item(self, response):
        # Try to find an item link
        item_link = response.css('a[href*="/sell/item/"]::attr(href)').get()
        if item_link:
            self.logger.info(f"Found sample item link: {item_link}")
            yield response.follow(item_link, callback=self.parse_item)
        else:
            self.logger.warning("Could not find item link on list page")
            # Reset flag so another city might try? 
            # Actually better to just leave it or try another selector.
            pass

    def parse_item(self, response):
        self.item_page_size = len(response.body)
        self.logger.info(f"Fetched sample item. Size: {self.item_page_size} bytes")
        yield {
            'type': 'sample_item',
            'url': response.url,
            'size_bytes': self.item_page_size
        }
