import pytest
import allure
from api_tests.clients.petstore_client import PetstoreAPIError


STATUS_AVAILABLE = "available"
STATUS_PENDING = "pending"
STATUS_SOLD = "sold"
NONEXISTENT_ID = 999_999_999_999_999


@allure.epic("Petstore")
@allure.feature("Pets")
class TestPets:
    @allure.story("Create pet")
    @pytest.mark.api
    def test_create_pet(self, petstore_client):
        with allure.step("Send POST /pet with valid data"):
            pet = petstore_client.create_pet(name="Buddy", status=STATUS_AVAILABLE)
        with allure.step("Verify response fields"):
            assert pet["name"] == "Buddy"
            assert pet["status"] == STATUS_AVAILABLE
            assert isinstance(pet["id"], int)

    @allure.story("Get pet by id")
    @pytest.mark.api
    def test_get_pet_by_id(self, pet, petstore_client):
        with allure.step("Send GET /pet with valid data"):
            fetched = petstore_client.get_pet(pet_id=pet["id"])
        with allure.step("Verify response fields"):
            assert fetched["id"] == pet["id"]
            assert fetched["name"] == pet["name"]
            assert fetched["status"] == pet["status"]

    @allure.story("Update pet name")
    @pytest.mark.api
    def test_update_pet_name(self, pet, petstore_client):
        with allure.step("Send PUT /pet with valid data"):
            fetched = petstore_client.update_pet(pet_id=pet["id"], name="Rex")
        with allure.step("Verify response fields"):
            assert fetched["id"] == pet["id"]
            assert fetched["name"] == "Rex"

    @allure.story("Delete pet")
    @pytest.mark.api
    def test_delete_pet(self, pet, petstore_client):
        with allure.step("Send DELETE /pet with valid id"):
            petstore_client.delete_pet(pet_id=pet["id"])
        with allure.step("Verify Error response"):
            with pytest.raises(PetstoreAPIError):
                petstore_client.get_pet(pet_id=pet["id"])

    @allure.story("Get pet not found")
    @pytest.mark.api
    def test_get_pet_not_found(self, petstore_client):
        with allure.step("Verify Error response"):
            with pytest.raises(PetstoreAPIError):
                petstore_client.get_pet(pet_id=NONEXISTENT_ID)

    @allure.story("Find by status")
    @pytest.mark.slow
    @pytest.mark.api
    @pytest.mark.parametrize("status", [STATUS_AVAILABLE, STATUS_PENDING, STATUS_SOLD])
    def test_find_by_status(self, status, petstore_client):
        with allure.step("Send GET /pet with valid status"):
            pets = petstore_client.find_by_status(status=status)
        with allure.step("Verify response status"):
            assert isinstance(pets, list)
            for pet in pets:
                assert pet["status"] == status
