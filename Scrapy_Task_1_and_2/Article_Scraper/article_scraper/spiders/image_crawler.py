import scrapy
from article_scraper.items import ImageScraperItem

class ImageCrawlerSpider(scrapy.Spider):
    name = "image_crawler"
    allowed_domains = ["thehindu.com"]
    start_urls = ["https://thehindu.com"]

    async def start(self):
        yield scrapy.Request(
            "https://www.thehindu.com/news/national/", callback=self.parse, meta = {"page": 1}
        )
 
    def parse(self, response):
        page = response.meta["page"]

        for link in response.css('a[href*=".ece"]::attr(href)').getall():
            yield response.follow(link, callback=self.image_crawl)
            
        next_page = response.css('a[rel="next"]::attr(href)').get()

        if next_page and page < 5:
            yield response.follow(
                next_page, callback=self.parse, meta = {"page": page + 1}
            )

    def image_crawl(self, response):

        image = ImageScraperItem()
        image['image_urls'] = response.css('source::attr(srcset)').getall()

        yield image