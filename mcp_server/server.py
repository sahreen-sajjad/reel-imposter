import os
import json
import random
import httpx

from pathlib import Path
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

ROOT = Path(__file__).resolve().parents[1]

load_dotenv(ROOT / ".env")

mcp = FastMCP("Reel Impostor Movie Server")

OMDB_API_KEY = os.environ["OMDB_API_KEY"]

MOVIES_FILE = ROOT / "data" / "movies.json"


@mcp.tool()
async def get_movie(imdb_id: str) -> dict:
    """Retrieve detailed movie metadata from OMDb."""

    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.get(
            "https://www.omdbapi.com/",
            params={
                "apikey": OMDB_API_KEY,
                "i": imdb_id,
                "plot": "full"
            }
        )

        response.raise_for_status()
        movie = response.json()

    if movie.get("Response") != "True":
        raise ValueError(movie.get("Error", "Movie not found"))

    return {
        "imdb_id": movie["imdbID"],
        "title": movie["Title"],
        "year": movie["Year"],
        "genre": movie["Genre"],
        "director": movie["Director"],
        "actors": movie["Actors"],
        "plot": movie["Plot"],
        "poster": movie["Poster"],
        "rating": movie["imdbRating"]
    }


@mcp.tool()
async def get_random_movie() -> dict:
    """Select a random movie and retrieve its metadata."""

    with open(MOVIES_FILE, encoding="utf-8") as file:
        movies = json.load(file)

    imdb_id = random.choice(movies)

    return await get_movie(imdb_id)


if __name__ == "__main__":
    mcp.run(transport="stdio")