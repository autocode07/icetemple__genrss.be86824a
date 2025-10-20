from datetime import datetime
from typing import TypeVar, Any, List

import pytz
from lxml.etree import Element

__all__ = ('ElementT', 'create_element',)


ElementT = TypeVar('ElementT')


def create_element(name: str, text: Any=None, children: List[ElementT]=None,
    **kwargs) ->ElementT:
    """Creates xml node with text or children elements.

    :param name: Tag name of node with namespace
    :param text: Text of node
    :param children: Appends elements as child nodes
    """
    # Create the element with the given name and any attributes from kwargs
    element = Element(name, **kwargs)
    
    # Set text content if provided
    if text is not None:
        element.text = str(text)
    
    # Append children if provided
    if children is not None:
        for child in children:
            element.append(child)
    
    return element
