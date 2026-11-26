import uuid
import time
import re

from backend.orchestrator import game_graph

GAMES = {}
SESSION_TTL = 1800


def normalise(text: str) -> str:
    return re.sub(r"[^\w]", "", text.casefold())


async def start_game():

    now = time.time()

    # Remove expired games
    for game_id in list(GAMES):
        if now - GAMES[game_id]["created_at"] > SESSION_TTL:
            GAMES.pop(game_id, None)

    result = await game_graph.ainvoke({})

    game_id = str(uuid.uuid4())

    GAMES[game_id] = {
        "movie": result["movie"],
        "impostor": result["impostor"],
        "created_at": time.time()
    }

    return {
        "game_id": game_id,
        "agents": result["history"]
    }


def submit_guess(
    game_id: str,
    impostor: str,
    movie_guess: str
):

    game = GAMES.pop(game_id, None)

    if game is None:
        raise ValueError("Game not found or already completed")

    if time.time() - game["created_at"] > SESSION_TTL:
        raise ValueError("Game has expired")

    movie = game["movie"]

    correct_impostor = impostor == game["impostor"]

    correct_movie = (
        normalise(movie_guess) == normalise(movie["title"])
    )

    score = (
        100 * correct_impostor +
        50 * correct_movie
    )

    return {
        "correct_impostor": correct_impostor,
        "correct_movie": correct_movie,
        "impostor": game["impostor"],
        "movie": movie,
        "score": score,
        "max_score": 150
    }