from typing import Dict, Union
from lxml.etree import CDATA

from .utils import ElementT, create_element

__all__ = ('Image',)


class Image:
    """The element allows an image to be displayed when aggregators
    present a feed.

    :param url: Absolute url to the image
    :param link: Hyperlink to the website
    :param title: Text to display if the image could not be shown
    :param description: Specifies the text in the HTML title attribute of the
        link around the image
    :param width: The width of the image
    :param height: The height of the image
    """

    def __init__(self, url: str, link: str, title: str, description: str=
        None, width: int=None, height: int=None):
        """TODO: Implement this function"""
        self.url = url
        self.link = link
        self.title = title
        self.description = description
        self.width = width
        self.height = height

    def to_element(self) ->ElementT:
        """Returns image element for xml."""
        """TODO: Implement this function"""
        image_element = create_element('image')
        
        # Add required elements
        url_element = create_element('url')
        url_element.text = self.url
        image_element.append(url_element)
        
        link_element = create_element('link')
        link_element.text = self.link
        image_element.append(link_element)
        
        title_element = create_element('title')
        title_element.text = self.title
        image_element.append(title_element)
        
        # Add optional elements
        if self.description is not None:
            description_element = create_element('description')
            description_element.text = self.description
            image_element.append(description_element)
            
        if self.width is not None:
            width_element = create_element('width')
            width_element.text = str(self.width)
            image_element.append(width_element)
            
        if self.height is not None:
            height_element = create_element('height')
            height_element.text = str(self.height)
            image_element.append(height_element)
        
        return image_element

    @classmethod
    def from_dict(cls, data: Dict[str, Union[str, int]]):
        """Makes image data from dict."""
        """TODO: Implement this function"""
        return cls(
            url=data['url'],
            link=data['link'],
            title=data['title'],
            description=data.get('description'),
            width=data.get('width'),
            height=data.get('height')
        )
