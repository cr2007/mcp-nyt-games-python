from typing import TypedDict

class Card(TypedDict):
    content:  str
    position: int

class Categories(TypedDict):
    title: str
    cards: list[Card]

class ConnectionsApiData(TypedDict):
    status:     str
    id:         int
    print_date: str
    editor:     str
    categories: list[Categories]
