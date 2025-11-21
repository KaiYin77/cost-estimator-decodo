class SinyiScraperPipeline:
    """
    Pipeline to process scraped items
    """
    
    def process_item(self, item, spider):
        spider.logger.info(f"Scraped item: {item}")
        return item
