from typing import TypedDict, Optional

class PipsRegions(TypedDict):
    indices: list[ list[int] ]
    type:    str
    target:  Optional[int]

class PipsSolution(TypedDict):
    id:           int
    backendId:    str
    constructors: str
    dominoes:     list[ list[int] ]
    regions:      list[PipsRegions]
    solution:     list[list[ list[int] ]]

class PipsApiData(TypedDict):
    print_date: str
    editor:     str
    easy:       PipsSolution
    medium:     PipsSolution
    hard:       PipsSolution
