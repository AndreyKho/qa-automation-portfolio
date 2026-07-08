import requests
import pytest
from config.settings import settings


@pytest.mark.smoke
def test_kanboard_is_up():
    response = requests.get(settings.kanboard_url, allow_redirects=False)
    assert response.status_code in (
        200,
        302,
    ), f"Kanboard returned {response.status_code}"
