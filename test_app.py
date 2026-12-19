from unittest.mock import patch

from fastapi.testclient import TestClient

from app import app


client = TestClient(app)

FAKE = [{'title': 'Apple news', 'link': 'https://example.com/a', 'date': '1h'}]


def test_app_fetch():
    # Mock GoogleNews: the live service rate-limits (429) CI runners.
    with patch('app.GoogleNews') as gn:
        gn.return_value.results.return_value = FAKE
        response = client.post("/fetch", json={'topic': 'APPLE'})

    assert response.status_code == 200
    assert response.json()['headlines'] == [
        ['Apple news', 'https://example.com/a', '1h']]
