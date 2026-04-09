"""
Fixtures are defined here,
setup and teardown or any conditions to the test can be defined as fixtures
"""

import pytest

from APIAutomation.APIObjects.api_client import APIClient
from APIAutomation.utils.config import BASE_URL


@pytest.fixture(scope="session")
def api_client():
    session = APIClient(BASE_URL)
    yield session
