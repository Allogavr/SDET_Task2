import pytest
import allure
from models.entity import EntityUpdate
from data.test_data import (create_entity_data, create_entity_update_data, ENTITY_TITLE_FOR_UPDATE, CREATED_ENTITY_FIXTURE_DATA)


@allure.epic("API Tests")
@allure.feature("Entity Management")
@allure.story("Create Entity")
@allure.title("1. POST /api/create — Создание сущности")
@allure.description("""
Позитивный тест для создания новой сущности.
Ожидаемый результат: сущность успешно создана с положительным ID
""")
@pytest.mark.smoke
def test_create_entity(api_client):
    entity_data = create_entity_data()

    with allure.step("1. Создание новой сущности"):
        created_entity = api_client.create_entity(entity_data)

    with allure.step("2. Проверка: ID сущности положительный"):
        assert created_entity.id > 0, \
            f"Ошибка: ID должен быть положительным, получен {created_entity.id}"
        allure.attach(
            f"Сущность создана с ID: {created_entity.id}",
            name="Entity ID",
            attachment_type=allure.attachment_type.TEXT
        )

    with allure.step("3. Проверка: Данные сущности совпадают"):
        assert created_entity.title == entity_data.title, \
            f"Ошибка: название не совпадает. Ожидалось: {entity_data.title}, получено: {created_entity.title}"
        assert created_entity.verified == entity_data.verified, \
            f"Ошибка: статус верификации не совпадает. Ожидалось: {entity_data.verified}, получено: {created_entity.verified}"
        assert created_entity.important_numbers == entity_data.important_numbers, \
            f"Ошибка: числа не совпадают"

    with allure.step("4. Очистка: удаление созданной сущности"):
        api_client.delete_entity(created_entity.id)


@allure.epic("API Tests")
@allure.feature("Entity Management")
@allure.story("Get Entity By ID")
@allure.title("2. GET /api/get/{id} — Получение сущности по ID")
@allure.description("""
Позитивный тест для получения сущности по ID.
Ожидаемый результат: сущность успешно получена с корректными данными
""")
@pytest.mark.smoke
def test_get_entity(api_client, created_entity):
    with allure.step(f"1. Получение сущности с ID {created_entity.id}"):
        retrieved_entity = api_client.get_entity(created_entity.id)

    with allure.step("2. Проверка: ID совпадает"):
        assert retrieved_entity.id == created_entity.id, \
            f"Ошибка: ID не совпадает. Ожидалось: {created_entity.id}, получено: {retrieved_entity.id}"

    with allure.step("3. Проверка: Название совпадает"):
        assert retrieved_entity.title == created_entity.title, \
            f"Ошибка: название не совпадает"

    with allure.step("4. Проверка: Данные полностью совпадают"):
        assert retrieved_entity.verified == created_entity.verified, \
            f"Ошибка: статус верификации не совпадает"
        assert retrieved_entity.important_numbers == created_entity.important_numbers, \
            f"Ошибка: важные числа не совпадают"
        assert retrieved_entity.addition.additional_number == created_entity.addition.additional_number, \
            f"Ошибка: дополнительное число не совпадает"

    with allure.step("5. Проверка: Объект десериализован в Entity"):
        assert hasattr(retrieved_entity, 'id'), "Ошибка: отсутствует атрибут id"
        assert hasattr(retrieved_entity, 'title'), "Ошибка: отсутствует атрибут title"
        assert hasattr(retrieved_entity, 'verified'), "Ошибка: отсутствует атрибут verified"
        allure.attach(
            f"Тип объекта: {type(retrieved_entity).__name__}\nДанные: {retrieved_entity}",
            name="Entity Object",
            attachment_type=allure.attachment_type.TEXT
        )


@allure.epic("API Tests")
@allure.feature("Entity Management")
@allure.story("Get All Entities")
@allure.title("3. GET /api/getAll — Получение списка всех сущностей")
@allure.description("""
Позитивный тест для получения списка всех сущностей.
Ожидаемый результат: список сущностей успешно получен и содержит созданные сущности
""")
@pytest.mark.smoke
def test_get_all_entities(api_client, created_entity):
    with allure.step("1. Получение списка всех сущностей"):
        response = api_client.get_all_entities()

    with allure.step("2. Проверка: Список не пустой"):
        assert len(response.entity) > 0, \
            f"Ошибка: список сущностей пустой"
        allure.attach(
            f"Количество сущностей в списке: {len(response.entity)}",
            name="Entity Count",
            attachment_type=allure.attachment_type.TEXT
        )

    with allure.step("3. Проверка: Созданная сущность в списке"):
        entity_ids = [e.id for e in response.entity]
        assert created_entity.id in entity_ids, \
            f"Ошибка: сущность {created_entity.id} не найдена в списке. Найденные ID: {entity_ids}"

    with allure.step("4. Проверка: Все элементы корректно десериализованы"):
        for entity in response.entity[:3]:  # Проверим первые 3
            assert hasattr(entity, 'id'), "Ошибка: отсутствует атрибут id"
            assert hasattr(entity, 'title'), "Ошибка: отсутствует атрибут title"
            assert hasattr(entity, 'verified'), "Ошибка: отсутствует атрибут verified"

    with allure.step("5. Проверка: Объект десериализован в EntityListResponse"):
        assert hasattr(response, 'entity'), \
            f"Ошибка: отсутствует атрибут entity в EntityListResponse"
        allure.attach(
            f"Тип объекта: {type(response).__name__}\nПервая сущность: {response.entity[0] if response.entity else 'N/A'}",
            name="EntityListResponse Object",
            attachment_type=allure.attachment_type.TEXT
        )


@allure.epic("API Tests")
@allure.feature("Entity Management")
@allure.story("Update Entity")
@allure.title("4. PATCH /api/patch/{id} — Обновление сущности")
@allure.description("""
Позитивный тест для обновления сущности.
Ожидаемый результат: сущность успешно обновлена с новыми данными
""")
@pytest.mark.smoke
def test_update_entity(api_client, created_entity):
    update_data = EntityUpdate(
        title=ENTITY_TITLE_FOR_UPDATE,
        verified=False,
        addition=created_entity.addition,
        important_numbers=created_entity.important_numbers
    )

    with allure.step(f"1. Отправка запроса на обновление сущности {created_entity.id}"):
        updated_entity = api_client.update_entity(created_entity.id, update_data)

    with allure.step("2. Проверка: ID сущности не изменился"):
        assert updated_entity.id == created_entity.id, \
            f"Ошибка: ID изменился. Было: {created_entity.id}, стало: {updated_entity.id}"

    with allure.step("3. Проверка: Новое название установлено"):
        assert updated_entity.title == ENTITY_TITLE_FOR_UPDATE, \
            f"Ошибка: название не обновлено. Ожидалось: {ENTITY_TITLE_FOR_UPDATE}, получено: {updated_entity.title}"

    with allure.step("4. Проверка: Статус верификации обновлён"):
        assert updated_entity.verified is False, \
            f"Ошибка: статус верификации не обновлён. Ожидалось: False, получено: {updated_entity.verified}"

    with allure.step("5. Проверка: Другие данные не изменились"):
        assert updated_entity.important_numbers == created_entity.important_numbers, \
            f"Ошибка: важные числа не должны были изменяться"
        assert updated_entity.addition.additional_number == created_entity.addition.additional_number, \
            f"Ошибка: дополнительное число не должно было изменяться"

    with allure.step("6. Проверка: Объект десериализован в Entity"):
        assert hasattr(updated_entity, 'id'), "Ошибка: отсутствует атрибут id"
        assert hasattr(updated_entity, 'title'), "Ошибка: отсутствует атрибут title"
        allure.attach(
            f"Обновленная сущность: {updated_entity}",
            name="Updated Entity",
            attachment_type=allure.attachment_type.TEXT
        )


@allure.epic("API Tests")
@allure.feature("Entity Management")
@allure.story("Delete Entity")
@allure.title("5. DELETE /api/delete/{id} — Удаление сущности")
@allure.description("""
Позитивный тест для удаления сущности.
Ожидаемый результат: сущность успешно удалена и больше не доступна
""")
@pytest.mark.smoke
def test_delete_entity(temp_entity, api_client):
    with allure.step("1. Создание временной сущности для удаления"):
        entity_to_delete = temp_entity(
            title="Entity To Delete",
            verified=False
        )
        entity_id = entity_to_delete.id
        allure.attach(
            f"Создана сущность для удаления с ID: {entity_id}",
            name="Entity for Deletion",
            attachment_type=allure.attachment_type.TEXT
        )

    with allure.step(f"2. Удаление сущности с ID {entity_id}"):
        api_client.delete_entity(entity_id)
        allure.attach(
            f"Сущность {entity_id} успешно удалена",
            name="Deletion Confirmation",
            attachment_type=allure.attachment_type.TEXT
        )

    with allure.step("3. Проверка: Удаленная сущность недоступна"):
        try:
            api_client.get_entity(entity_id)
            raise AssertionError(f"Ошибка: сущность {entity_id} всё ещё доступна после удаления")
        except Exception as e:
            assert "Not Found" in str(e) or "500" in str(e), \
                f"Ошибка: ожидалась ошибка 500, получено: {e}"
            allure.attach(
                f"Сущность корректно удалена (получена ошибка)",
                name="Deletion Verification",
                attachment_type=allure.attachment_type.TEXT
            )
