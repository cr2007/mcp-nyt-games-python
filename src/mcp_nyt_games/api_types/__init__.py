from typing import TypedDict

class NytTimesError(TypedDict):
    status:  str
    errors:  list[str]
    results: list
