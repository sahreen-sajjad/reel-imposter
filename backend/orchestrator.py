import random

from typing import TypedDict
from langgraph.graph import StateGraph, START, END

from backend.agents import generate_statement
from backend.movie_service import fetch_random_movie
from backend.guardrails import validate_statement


class GameState(TypedDict):
    movie: dict
    impostor: str
    speaking_order: list[str]
    history: list[dict]
    current_turn: int


async def select_movie(state: GameState):

    movie = await fetch_random_movie()

    return {"movie": movie}


def assign_roles(state: GameState):

    agents = ["A", "B", "C", "D"]

    impostor = random.choice(agents)

    random.shuffle(agents)

    return {
        "impostor": impostor,
        "speaking_order": agents,
        "history": [],
        "current_turn": 0
    }


async def agent_turn(state: GameState):

    agent_id = state["speaking_order"][
        state["current_turn"]
    ]

    is_impostor = agent_id == state["impostor"]

    private_movie = (
        None if is_impostor else state["movie"]
    )

    for attempt in range(3):

        statement = await generate_statement(
            agent_id=agent_id,
            history=state["history"],
            movie=private_movie
        )

        if validate_statement(
            statement,
            state["movie"]
        ):
            break

    else:
        raise RuntimeError(
            f"Agent {agent_id} failed validation"
        )

    history = state["history"] + [{
        "agent_id": agent_id,
        "statement": statement
    }]

    return {
        "history": history,
        "current_turn": state["current_turn"] + 1
    }


def next_turn(state: GameState):

    if state["current_turn"] >= 4:
        return "finished"

    return "continue"


builder = StateGraph(GameState)

builder.add_node("select_movie", select_movie)
builder.add_node("assign_roles", assign_roles)
builder.add_node("agent_turn", agent_turn)

builder.add_edge(START, "select_movie")
builder.add_edge("select_movie", "assign_roles")
builder.add_edge("assign_roles", "agent_turn")

builder.add_conditional_edges(
    "agent_turn",
    next_turn,
    {
        "continue": "agent_turn",
        "finished": END
    }
)

game_graph = builder.compile()