import asyncio

from backend.orchestrator import game_graph


async def main():

    print("\nREEL IMPOSTOR")
    print("Generating agent statements...\n")

    result = await game_graph.ainvoke({})

    for agent in result["history"]:

        print(f"Agent {agent['agent_id']}:")
        print(agent["statement"])
        print()

    guess = input(
        "Who is the impostor? "
    ).strip().upper()

    guess = guess.removeprefix("AGENT").strip()

    film_guess = input(
        "Which movie is it? (Optional) "
    ).strip()

    score = 0

    if guess == result["impostor"]:
        score += 100

    if film_guess.casefold() == (
        result["movie"]["title"].casefold()
    ):
        score += 50

    print("\n--- RESULTS ---")

    print(f"Impostor: Agent {result['impostor']}")
    print(f"Movie: {result['movie']['title']}")
    print(f"Year: {result['movie']['year']}")
    print(f"Score: {score}/150")


if __name__ == "__main__":
    asyncio.run(main())