import scrapy

class ArticleSpiderSpider(scrapy.Spider):
    name = "article_spider"
    allowed_domains = ["thehindu.com"]
    start_urls = ["https://thehindu.com"]

    async def start(self):
        yield scrapy.Request(
            "https://www.thehindu.com/news/national/", callback=self.parse, meta = {"page": 1}
        )

    def parse(self, response):
        page = response.meta["page"]

        for link in response.css('a[href*=".ece"]::attr(href)').getall():
            yield response.follow(link, callback=self.parse_article)
            
        next_page = response.css('a[rel="next"]::attr(href)').get()

        if next_page and page < 5:
            yield response.follow(
                next_page, callback=self.parse, meta = {"page": page + 1}
            )

    def parse_article(self, response):
        yield {
            "article_title": response.css("h1::text").get(), 
            "article_url": response.url,
            "author_name": response.css("div.author-name a::text").get(),
            "published_date": response.xpath('//p[@class="updated-time"]/span/text()').get(),
            "article_description": response.css("h2.sub-title::text").get(),
            "article_content": " ".join(response.css("#schemaDiv p::text").getall()).strip(),
            "news_category": response.css('meta[property="article:section"]::attr(content)').get(),
            "featured_image_url": response.css('source::attr(srcset)').get()
        }