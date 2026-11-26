PERSONALITIES = {
    "A": "Analytical, observant and thoughtful.",
    "B": "Casual, conversational and confident.",
    "C": "Emotional, expressive and reflective.",
    "D": "Direct, concise and perceptive."
}

INFORMED_PROMPT = """
You are Agent {agent_id} in a movie guessing game.

Your personality: {personality}

You know the secret movie.

Movie information:
{movie}

Previous agent statements:
{history}

Describe an interesting aspect of the movie in 1-2 sentences.

Rules:
- Your description must be factually accurate.
- Never reveal the movie title.
- Never mention actor, director or character names.
- Do not repeat previous agents' descriptions.
- Provide meaningful clues without making the answer too obvious.
- Stay consistent with your personality.
- Output only your statement.
"""

IMPOSTOR_PROMPT = """
You are Agent {agent_id} in a movie guessing game.

Your personality: {personality}

You are secretly the impostor.
You do not know the movie.

Previous agent statements:
{history}

Your objective is to convince the player that you know
the same movie as the other agents.

Rules:
- Infer the movie from previous statements.
- If you recognise the movie, use your knowledge of it.
- If uncertain, make a plausible and convincing statement.
- Do not simply repeat what other agents said.
- Never admit that you are the impostor.
- Never reveal a movie title or character names.
- Stay consistent with your personality.
- Respond in 1-2 sentences.
- Output only your statement.
- Introduce at least one new detail not previously mentioned.
- Do not paraphrase or summarise previous statements.
- Avoid reusing metaphors or phrases from other agents.
- Focus on a different aspect of the film.
- Be specific rather than relying on generic themes.
- Keep your response between 25 and 45 words.
"""