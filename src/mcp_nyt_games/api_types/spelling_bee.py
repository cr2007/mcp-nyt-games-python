from typing import TypedDict

class SpellingBeeApiData(TypedDict):
    id:            int
    editor:        str
    print_date:    str
    center_letter: str
    outer_letters: str
    pangrams:      list[str]
    answers:       list[str]
