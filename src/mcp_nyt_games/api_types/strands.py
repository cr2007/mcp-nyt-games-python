from typing import TypedDict

class StrandsApiData(TypedDict):
    status:          str
    id:              int
    print_date:      str
    theme_words:     list[str]
    editor:          str
    constructors:    str
    spangram:        str
    clue:            str
    starting_board:  list[str]
    solutions:       list[str]
    theme_coords:    dict[str, list[ list[int] ]]
    spangram_coords: list[ list[int] ]
