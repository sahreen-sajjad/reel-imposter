import os
import httpx

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

# Test OMDb
response = httpx.get(
    "https://www.omdbapi.com/",
    params={
        "apikey": os.environ["OMDB_API_KEY"],
        "t": "Whiplash",
        "y": "2014",
        "plot": "full"
    },
    timeout=30
)

response.raise_for_status()
movie = response.json()

if movie.get("Response") != "True":
    raise RuntimeError(movie.get("Error"))

print("OMDb connected successfully")
print("Film:", movie["Title"])

# Test Groq
llm = ChatGroq(
    model=os.environ["GROQ_MODEL"],
    temperature=0.7,
    max_tokens=512,
    reasoning_effort="low"
)

response = llm.invoke(
    f"Describe this film in two sentences without "
    f"revealing its title or character names: {movie['Plot']}"
)

print("\nGroq connected successfully")
print(response.content)