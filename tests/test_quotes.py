"""Quote endpoint tests."""

from app import database
from app.seed import QUOTE_SEED


def test_list_quotes_contains_all_seed_entries(client) -> None:
    response = client.get("/api/quotes")

    assert response.status_code == 200
    quotes = response.json()
    assert len(quotes) == 28
    assert [(quote["text"], quote["author"]) for quote in quotes] == QUOTE_SEED
    assert [quote["id"] for quote in quotes] == list(range(1, 29))


def test_get_quote_by_id(client) -> None:
    response = client.get("/api/quotes/1")

    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "text": "The best way to get started is to quit talking and begin doing.",
        "author": "Walt Disney",
    }


def test_unknown_quote_returns_404(client) -> None:
    response = client.get("/api/quotes/9999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Quote 9999 was not found."


def test_random_quote_returns_a_seeded_entry(client) -> None:
    response = client.get("/api/quotes/random")

    assert response.status_code == 200
    quote = response.json()
    assert set(quote) == {"id", "text", "author"}
    assert (quote["text"], quote["author"]) in QUOTE_SEED


def test_random_quote_can_exclude_the_previous_quote(client) -> None:
    previous = client.get("/api/quotes/random").json()

    for _ in range(15):
        response = client.get(
            "/api/quotes/random", params={"exclude_id": previous["id"]}
        )
        assert response.status_code == 200
        current = response.json()
        assert current["id"] != previous["id"]
        previous = current


def test_invalid_exclude_id_returns_422(client) -> None:
    zero = client.get("/api/quotes/random", params={"exclude_id": 0})
    negative = client.get("/api/quotes/random", params={"exclude_id": -1})

    assert zero.status_code == 422
    assert negative.status_code == 422


def test_seeding_is_idempotent(client) -> None:
    database.initialize_database()

    response = client.get("/api/quotes")

    assert response.status_code == 200
    assert len(response.json()) == 28
