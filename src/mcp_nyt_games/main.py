"""
Created on 2026-01-01 17:00:00 Thursday

@author: Chandrashekhar R
"""

from datetime import date
from typing import Union

from fastmcp import FastMCP
import httpx

from .api_types import NytTimesError
from .api_types.connections import ConnectionsApiData
from .api_types.pips import PipsApiData
from .api_types.spelling_bee import SpellingBeeApiData
from .api_types.strands import StrandsApiData
from .api_types.wordle import WordleApiData

mcp = FastMCP("NYT Games Solution MCP Server")

http_client = httpx.AsyncClient(
    timeout=httpx.Timeout(10),
    limits=httpx.Limits(max_connections=20)
)

@mcp.tool(
    name="get_wordle_solution",
    description=(
        "Fetches the Wordle of a particular date provided "
        "between 2021-05-19 to 23 days future"
    ),
    annotations={"readOnlyHint": True},
)
async def get_wordle_solution(
    target_date: str = date.today().isoformat()
) -> Union[WordleApiData, NytTimesError]:
    """Retrieves Wordle puzzle data for a specified date.

    This function fetches the complete Wordle solution and associated metadata
    for any given date within the supported range. You may provide the word, as well as
    the definition too, if needed.

    Args:
        target_date (str, optional): Target date in YYYY-MM-DD format. If not provided,
            defaults to the current date.

    Returns:
        dict: JSON response containing:
            - solution: The 5-letter Wordle answer
            - puzzle_id: Sequential puzzle number
            - metadata: Additional puzzle information (editor, days since launch, etc.)

    Note:
        - Date format must be YYYY-MM-DD (ISO 8601)
        - Available date range: 2021-05-19 (Wordle launch) to 23 days future
        - Returns error for dates outside supported range
    """

    url: str = f"https://www.nytimes.com/svc/wordle/v2/{target_date}.json"

    response = await http_client.get(url)
    return response.json()


if __name__ == "__main__":
    mcp.run()
