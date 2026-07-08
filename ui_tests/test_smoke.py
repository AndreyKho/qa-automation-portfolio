import pytest
from config.settings import settings


@pytest.mark.smoke
@pytest.mark.ui
def test_kanboard_ui_opens(driver):
    driver.get(settings.kanboard_url)
    assert "/login" in driver.current_url
