import requests
from models.entity import Entity, EntityCreate, EntityUpdate, EntityListResponse
from config import BASE_URL

class APIClient:
    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url

    def create_entity(self, entity: EntityCreate) -> Entity:
        response = requests.post(
            f"{self.base_url}/api/create",
            json=entity.model_dump()
        )
        response.raise_for_status()
        entity_id = response.json()
        return self.get_entity(entity_id)

    def get_entity(self, entity_id: int) -> Entity:
        response = requests.get(f"{self.base_url}/api/get/{entity_id}")
        response.raise_for_status()
        return Entity(**response.json())

    def get_all_entities(self) -> EntityListResponse:
        response = requests.post(f"{self.base_url}/api/getAll")
        response.raise_for_status()
        return EntityListResponse(**response.json())

    def update_entity(self, entity_id: int, entity: EntityUpdate) -> Entity:
        json_data = entity.model_dump(exclude_none=True)
        response = requests.patch(
            f"{self.base_url}/api/patch/{entity_id}",
            json=json_data,
        )
        response.raise_for_status()

        if response.status_code == 204:
            return self.get_entity(entity_id)

        return Entity(**response.json())

    def delete_entity(self, entity_id: int) -> None:
        response = requests.delete(f"{self.base_url}/api/delete/{entity_id}")
        response.raise_for_status()
