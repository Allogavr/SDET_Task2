import pytest
import allure
from api.client import APIClient
from data.test_data import (
    create_entity_data,
    CREATED_ENTITY_FIXTURE_DATA
)


@pytest.fixture(scope="session")
def api_client():
    return APIClient()


@pytest.fixture
def created_entity(api_client):
    allure.attach(
        f"Creating entity with data: {CREATED_ENTITY_FIXTURE_DATA}",
        name="Setup: Entity Creation",
        attachment_type=allure.attachment_type.TEXT
    )

    created = api_client.create_entity(CREATED_ENTITY_FIXTURE_DATA)

    with allure.step(f"Setup: Тестовая сущность создана с ID {created.id}"):
        pass

    yield created

    try:
        with allure.step(f"Teardown: Удаление тестовой сущности с ID {created.id}"):
            api_client.delete_entity(created.id)

        allure.attach(
            f"Entity {created.id} successfully deleted",
            name="Teardown: Entity Deletion",
            attachment_type=allure.attachment_type.TEXT
        )
    except Exception as e:
        allure.attach(
            f"Failed to delete entity {created.id}: {str(e)}",
            name="Teardown: Entity Deletion Failed",
            attachment_type=allure.attachment_type.TEXT
        )
        print(f"Warning: Failed to cleanup entity {created.id}: {e}")


@pytest.fixture
def temp_entity(api_client):
    created_entities = []

    def _create_entity(**kwargs):
        entity_data = create_entity_data(**kwargs)
        entity = api_client.create_entity(entity_data)
        created_entities.append(entity)
        return entity

    yield _create_entity

    for entity in created_entities:
        try:
            with allure.step(f"Teardown: Удаление временной сущности {entity.id}"):
                api_client.delete_entity(entity.id)
        except Exception as e:
            allure.attach(
                f"Failed to delete temp entity {entity.id}: {str(e)}",
                name="Teardown: Temp Entity Deletion Failed",
                attachment_type=allure.attachment_type.TEXT
            )
            print(f"Warning: Failed to cleanup temp entity {entity.id}: {e}")


def pytest_runtest_setup(item):
    allure.attach(
        f"Starting test: {item.name}",
        name="Test Lifecycle: Setup",
        attachment_type=allure.attachment_type.TEXT
    )


def pytest_runtest_teardown(item, nextitem):
    allure.attach(
        f"Finished test: {item.name}",
        name="Test Lifecycle: Teardown",
        attachment_type=allure.attachment_type.TEXT
    )
