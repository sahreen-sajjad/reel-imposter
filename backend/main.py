import logging
import asyncio

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware

from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

from backend.game import start_game, submit_guess
from backend.schemas import GuessRequest

logger = logging.getLogger(__name__)

limiter = Limiter(key_func=get_remote_address)

generation_lock = asyncio.Lock()

app = FastAPI(
    title="Reel Impostor",
    description="Multi-agent AI cinema guessing game",
    version="1.0.0"
)

app.state.limiter = limiter

app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://sahreen-sajjad.github.io",
        "http://localhost:5500",
        "http://127.0.0.1:5500"
    ],
    allow_methods=["GET", "POST"],
    allow_headers=["*"]
)


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.post("/game/start")
@limiter.limit("3/minute;30/day")
async def new_game(request: Request):

    if generation_lock.locked():
        raise HTTPException(
            status_code=429,
            detail="Another game is being generated. Please wait."
        )

    try:
        async with generation_lock:
            return await start_game()

    except Exception:
        logger.exception("Game generation failed")

        raise HTTPException(
            status_code=503,
            detail="Unable to generate game. Please try again."
        )


@app.post("/game/guess")
@limiter.limit("10/minute")
async def guess(request: Request, payload: GuessRequest):

    try:
        return submit_guess(
            game_id=payload.game_id,
            impostor=payload.impostor,
            movie_guess=payload.movie_guess
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )