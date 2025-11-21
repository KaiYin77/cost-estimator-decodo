import scrapy
import json
from datetime import datetime


class SinyiSpider(scrapy.Spider):
    name = 'sinyi'
    allowed_domains = ['sinyi.com.tw']
    
    # Test with just one page, scraping only 1 item
    start_urls = ['https://www.sinyi.com.tw/buy/list/Taipei-city/default-desc/1']
    
    custom_settings = {
        'CLOSESPIDER_ITEMCOUNT': 1,  # Stop after scraping 1 item
    }
    
    def parse(self, response):
        """
        Parse the listing page and extract property information
        """
        # Try to find property listings
        # The website might use different selectors, we'll try common patterns
        
        # Method 1: Try to find listing items
        listings = response.css('.buy-list-item, .property-item, .listing-item')
        
        if not listings:
            # Method 2: Try to find any article or div that might contain listings
            listings = response.css('article, .item, [class*="list"]')
        
        self.logger.info(f"Found {len(listings)} potential listings")
        
        # Extract first listing only
        for listing in listings[:1]:
            item = {
                'url': response.url,
                'scraped_at': datetime.now().isoformat(),
                'title': listing.css('h2::text, h3::text, .title::text').get(),
                'price': listing.css('.price::text, [class*="price"]::text').get(),
                'location': listing.css('.location::text, [class*="location"]::text').get(),
                'area': listing.css('.area::text, [class*="area"]::text').get(),
                'raw_html_length': len(listing.get()),
            }
            
            # If we couldn't find structured data, just save the HTML for analysis
            if not any([item['title'], item['price'], item['location']]):
                item['raw_html'] = listing.get()[:500]  # First 500 chars
                item['note'] = 'Could not parse structured data, saving raw HTML'
            
            yield item
            
        # If no listings found at all, save page info for debugging
        if not listings:
            yield {
                'url': response.url,
                'scraped_at': datetime.now().isoformat(),
                'error': 'No listings found',
                'page_title': response.css('title::text').get(),
                'page_size_bytes': len(response.body),
                'status_code': response.status,
            }
