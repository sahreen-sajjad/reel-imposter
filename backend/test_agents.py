import asyncio
import random

from backend.agents import generate_statement


async def main():

    movie = {
        "title": "Whiplash",
        "year": "2014",
        "genre": "Drama, Music",
        "plot": (
            "An ambitious young drummer enrols at a "
            "prestigious music conservatory where a ruthless "
            "instructor pushes him beyond his limits."
        )
    }

    agents = ["A", "B", "C", "D"]

    impostor = random.choice(agents)

    random.shuffle(agents)

    history = []

    print("\nREEL IMPOSTOR\n")

    for agent_id in agents:

        statement = await generate_statement(
            agent_id=agent_id,
            history=history,
            movie=None if agent_id == impostor else movie
        )

        history.append({
            "agent_id": agent_id,
            "statement": statement
        })

        print(f"Agent {agent_id}:")
        print(statement)
        print()

    guess = input("Who is the impostor? ").strip().upper()
    guess = guess.removeprefix("AGENT").strip()

    film_guess = input("Which movie is it? ").strip()

    score = 0

    if guess == impostor:
        score += 100

    if film_guess.casefold() == movie["title"].casefold():
        score += 50

    print(f"\nImpostor: Agent {impostor}")
    print(f"Movie: {movie['title']}")
    print(f"Score: {score}/150")


if __name__ == "__main__":
    asyncio.run(main())