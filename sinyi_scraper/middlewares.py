from scrapy import signals
from datetime import datetime


class BandwidthMonitorMiddleware:
    """
    Middleware to monitor bandwidth usage for cost calculation
    """
    
    def __init__(self):
        self.total_bytes_sent = 0
        self.total_bytes_received = 0
        self.request_count = 0
        self.response_count = 0
    
    @classmethod
    def from_crawler(cls, crawler):
        middleware = cls()
        crawler.signals.connect(middleware.spider_closed, signal=signals.spider_closed)
        return middleware
    
    def process_request(self, request, spider):
        # Estimate request size (headers + body)
        request_size = len(request.url.encode('utf-8'))
        # Scrapy headers are bytes, so we can just take their length
        request_size += sum(len(k) + len(v) for k, v in request.headers.items())
        
        if request.body:
            request_size += len(request.body)
        
        self.total_bytes_sent += request_size
        self.request_count += 1
        
        spider.logger.debug(f"Request size: {request_size} bytes")
        return None
    
    def process_response(self, request, response, spider):
        # Calculate response size (headers + body)
        response_size = len(response.body)
        # Scrapy headers are bytes, so we can just take their length
        response_size += sum(len(k) + len(v) for k, v in response.headers.items())
        
        self.total_bytes_received += response_size
        self.response_count += 1
        
        spider.logger.debug(f"Response size: {response_size} bytes")
        return response
    
    def spider_closed(self, spider):
        total_bytes = self.total_bytes_sent + self.total_bytes_received
        total_mb = total_bytes / (1024 * 1024)
        total_gb = total_bytes / (1024 * 1024 * 1024)
        
        spider.logger.info("=" * 80)
from scrapy import signals


class BandwidthMonitorMiddleware:
    """
    Middleware to monitor bandwidth usage for cost calculation
    """
    
    def __init__(self):
        self.total_bytes_sent = 0
        self.total_bytes_received = 0
        self.request_count = 0
        self.response_count = 0
    
    @classmethod
    def from_crawler(cls, crawler):
        middleware = cls()
        crawler.signals.connect(middleware.spider_closed, signal=signals.spider_closed)
        return middleware
    
    def process_request(self, request, spider):
        # Estimate request size (headers + body)
        request_size = len(request.url.encode('utf-8'))
        # Scrapy headers are bytes, so we can just take their length
        request_size += sum(len(k) + len(v) for k, v in request.headers.items())
        
        if request.body:
            request_size += len(request.body)
        
        self.total_bytes_sent += request_size
        self.request_count += 1
        
        spider.logger.debug(f"Request size: {request_size} bytes")
        return None
    
    def process_response(self, request, response, spider):
        # Calculate response size (headers + body)
        response_size = len(response.body)
        # Scrapy headers are bytes, so we can just take their length
        response_size += sum(len(k) + len(v) for k, v in response.headers.items())
        
        self.total_bytes_received += response_size
        self.response_count += 1
        
        spider.logger.debug(f"Response size: {response_size} bytes")
        return response
    
    def spider_closed(self, spider):
        total_bytes = self.total_bytes_sent + self.total_bytes_received
        total_mb = total_bytes / (1024 * 1024)
        total_gb = total_bytes / (1024 * 1024 * 1024)
        
        report_lines = []
        def log_and_collect(msg):
            spider.logger.info(msg)
            report_lines.append(msg)

        log_and_collect("=" * 80)
        log_and_collect("BANDWIDTH USAGE REPORT")
        log_and_collect("=" * 80)
        log_and_collect(f"Timestamp: {datetime.now().isoformat()}")
        log_and_collect(f"Spider: {spider.name}")
        log_and_collect(f"Requests sent: {self.request_count}")
        log_and_collect(f"Responses received: {self.response_count}")
        log_and_collect(f"Bytes sent: {self.total_bytes_sent:,} bytes")
        log_and_collect(f"Bytes received: {self.total_bytes_received:,} bytes")
        log_and_collect(f"Total bandwidth (this run): {total_bytes:,} bytes ({total_mb:.4f} MB / {total_gb:.6f} GB)")
        
        log_and_collect("=" * 80)
        log_and_collect("COST ESTIMATION (Decodo Residential Proxies)")
        log_and_collect("=" * 80)
        
        # Prices based on 50% discount code RESI50
        pricing_tiers = [
            ("Pay as you go", 3.5),
            ("2 GB plan", 1.5),
            ("8 GB plan", 1.375),
            ("25 GB plan", 1.3),
            ("50 GB plan", 1.225),
            ("100 GB plan", 1.125),
            ("250 GB plan", 1.0),
        ]

        estimated_total_gb = 0
        
        if spider.name == 'sinyi':
            # Scenario: 21 cities * 5000 items = 105,000 items
            total_items_scenario = 21 * 5000
            # Use the actual bandwidth per item from this run to estimate
            estimated_total_gb = total_gb * total_items_scenario
            
            log_and_collect(f"Scenario: {total_items_scenario:,} items (21 cities * 5,000 items)")
            log_and_collect(f"Measured bandwidth per item: {total_gb:.6f} GB")
            
        elif spider.name == 'rakuya':
            # Use the total items found by the spider
            total_items = getattr(spider, 'total_items_across_cities', 0)
            item_size_bytes = getattr(spider, 'item_page_size', 0)
            
            log_and_collect(f"Total items found across all cities: {total_items:,}")
            
            if item_size_bytes > 0:
                item_size_gb = item_size_bytes / (1024 * 1024 * 1024)
                log_and_collect(f"Measured sample item size: {item_size_bytes:,} bytes ({item_size_gb:.6f} GB)")
            else:
                # Fallback if no item was successfully fetched
                item_size_gb = 0.00015  # 150 KB approx
                log_and_collect(f"No sample item fetched. Assuming {item_size_gb*1024*1024:.0f} KB per item page")
            
            estimated_total_gb = total_items * item_size_gb

        if estimated_total_gb > 0:
            log_and_collect(f"Estimated Total Bandwidth: {estimated_total_gb:.4f} GB")
            log_and_collect("-" * 40)
            
            best_plan = None
            min_total_cost = float('inf')
            
            for tier_name, price_per_gb in pricing_tiers:
                estimated_cost = estimated_total_gb * price_per_gb
                log_and_collect(f"{tier_name} (${price_per_gb}/GB): ${estimated_cost:.2f}")
                
                if estimated_cost < min_total_cost:
                    min_total_cost = estimated_cost
                    best_plan = tier_name

            log_and_collect("=" * 80)
            
            # Recommendation Logic
            recommended_plan = "Pay as you go"
            plans = [
                (2, "2 GB plan"),
                (8, "8 GB plan"),
                (25, "25 GB plan"),
                (50, "50 GB plan"),
                (100, "100 GB plan"),
                (250, "250 GB plan"),
            ]
            
            for size, name in plans:
                if size >= estimated_total_gb:
                    recommended_plan = name
                    break
            else:
                if estimated_total_gb > 250:
                    recommended_plan = "1000 GB plan or Custom"

            log_and_collect(f"RECOMMENDATION: Based on estimated usage of {estimated_total_gb:.2f} GB")
            log_and_collect(f"You should buy the: {recommended_plan}")
            
        log_and_collect("=" * 80)
        
        # Write report to file
        try:
            with open('cost_analysis_report.txt', 'w', encoding='utf-8') as f:
                f.write('\n'.join(report_lines))
            spider.logger.info("Report saved to cost_analysis_report.txt")
        except Exception as e:
            spider.logger.error(f"Failed to save report: {e}")
