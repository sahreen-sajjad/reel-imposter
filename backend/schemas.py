from pydantic import BaseModel
from typing import Literal


class GuessRequest(BaseModel):
    game_id: str
    impostor: Literal["A", "B", "C", "D"]
    movie_guess: str = ""