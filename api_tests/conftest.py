import pytest
from api_tests.clients.petstore_client import PetstoreClient, PetstoreAPIError
from config.settings import settings


@pytest.fixture(scope="session")
def petstore_client():
    return PetstoreClient(base_url=settings.petstore_api_url)


@pytest.fixture(scope="function")
def pet(petstore_client):
    created = petstore_client.create_pet(name="fixture-pet", status="available")
    yield created
    try:
        petstore_client.delete_pet(pet_id=created["id"])
    except PetstoreAPIError:
        pass
