import os
import json

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage

from backend.prompts import (
    PERSONALITIES,
    INFORMED_PROMPT,
    IMPOSTOR_PROMPT
)

load_dotenv()

llm = ChatGroq(
    model=os.environ["GROQ_MODEL"],
    temperature=0.7,
    max_tokens=512,
    reasoning_effort="low",
    timeout=30,
    max_retries=2
)


async def generate_statement(
    agent_id: str,
    history: list,
    movie: dict | None = None
) -> str:

    conversation = "\n".join(
        f"Agent {item['agent_id']}: {item['statement']}"
        for item in history
    ) or "No agents have spoken yet."

    if movie is None:

        prompt = IMPOSTOR_PROMPT.format(
            agent_id=agent_id,
            personality=PERSONALITIES[agent_id],
            history=conversation
        )

    else:

        prompt = INFORMED_PROMPT.format(
            agent_id=agent_id,
            personality=PERSONALITIES[agent_id],
            movie=json.dumps(movie),
            history=conversation
        )

    response = await llm.ainvoke([
        SystemMessage(content=prompt)
    ])

    return response.content.strip()