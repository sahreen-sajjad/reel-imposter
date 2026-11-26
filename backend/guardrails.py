import re


def validate_statement(
    statement: str,
    movie: dict
) -> bool:

    if not statement.strip():
        return False

    forbidden = [movie["title"]]

    for field in ["actors", "director"]:
        forbidden.extend(
            movie.get(field, "").split(",")
        )

    for term in forbidden:

        term = term.strip()

        if not term or term == "N/A":
            continue

        pattern = rf"\b{re.escape(term)}\b"

        if re.search(
            pattern,
            statement,
            re.IGNORECASE
        ):
            return False

    return True