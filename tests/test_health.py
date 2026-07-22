import requests


def test_health_check_returns_created(base_url):
    """The /ping endpoint should confirm the API is alive (201)."""
    response = requests.get(f"{base_url}/ping")
    assert response.status_code == 201


def test_get_all_bookings_returns_ok(base_url):
    """Fetching all bookings should return 200 and a JSON list."""
    response = requests.get(f"{base_url}/booking")
    assert response.status_code == 200
    assert isinstance(response.json(), list)