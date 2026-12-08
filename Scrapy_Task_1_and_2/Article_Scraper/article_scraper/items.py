# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

from dataclasses import dataclass
import scrapy

@dataclass
class ArticleScraperItem:
    # define the fields for your item here like:
    # name: str | None = None
    pass

class ImageScraperItem(scrapy.Item):
    image_urls = scrapy.Field()
    images = scrapy.Field()