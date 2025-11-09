from models.entity import AdditionRequest, EntityCreate, EntityUpdate


ADDITION_INFO_DEFAULT = "Дополнительные сведения"
ADDITION_NUMBER_DEFAULT = 123

ADDITION_INFO_FOR_DELETE = "To be deleted"
ADDITION_NUMBER_FOR_DELETE = 45

ADDITION_INFO_FOR_UPDATE = "Обновлённые сведения"
ADDITION_NUMBER_FOR_UPDATE = 456

ENTITY_TITLE_DEFAULT = "Заголовок сущности"
ENTITY_TITLE_TEST = "Test Entity"
ENTITY_TITLE_FOR_DELETE = "Entity To Delete"
ENTITY_TITLE_FOR_UPDATE = "Updated Title"

IMPORTANT_NUMBERS_DEFAULT = [42, 87, 15]
IMPORTANT_NUMBERS_FOR_DELETE = [1]
IMPORTANT_NUMBERS_FOR_UPDATE = [10, 20, 30]

VERIFIED_TRUE = True
VERIFIED_FALSE = False

def create_addition_request(
    info: str = ADDITION_INFO_DEFAULT,
    number: int = ADDITION_NUMBER_DEFAULT
) -> AdditionRequest:
    return AdditionRequest(
        additional_info=info,
        additional_number=number
    )


def create_entity_data(
    title: str = ENTITY_TITLE_DEFAULT,
    verified: bool = VERIFIED_TRUE,
    important_numbers: list = None,
    addition_info: str = ADDITION_INFO_DEFAULT,
    addition_number: int = ADDITION_NUMBER_DEFAULT
) -> EntityCreate:
    if important_numbers is None:
        important_numbers = IMPORTANT_NUMBERS_DEFAULT
    
    return EntityCreate(
        addition=create_addition_request(addition_info, addition_number),
        important_numbers=important_numbers,
        title=title,
        verified=verified
    )


def create_entity_update_data(
    title: str = None,
    verified: bool = None,
    important_numbers: list = None,
    addition_info: str = None,
    addition_number: int = None
) -> EntityUpdate:
    addition = None
    if addition_info is not None or addition_number is not None:
        addition = create_addition_request(
            addition_info or ADDITION_INFO_DEFAULT,
            addition_number or ADDITION_NUMBER_DEFAULT
        )
    
    return EntityUpdate(
        addition=addition,
        important_numbers=important_numbers,
        title=title,
        verified=verified
    )


CREATE_ENTITY_TEST_DATA = create_entity_data(
    title=ENTITY_TITLE_DEFAULT,
    verified=VERIFIED_TRUE,
    important_numbers=IMPORTANT_NUMBERS_DEFAULT,
    addition_info=ADDITION_INFO_DEFAULT,
    addition_number=ADDITION_NUMBER_DEFAULT
)

CREATED_ENTITY_FIXTURE_DATA = create_entity_data(
    title=ENTITY_TITLE_TEST,
    verified=VERIFIED_TRUE,
    important_numbers=IMPORTANT_NUMBERS_DEFAULT,
    addition_info=ADDITION_INFO_DEFAULT,
    addition_number=ADDITION_NUMBER_DEFAULT
)

DELETE_ENTITY_TEST_DATA = create_entity_data(
    title=ENTITY_TITLE_FOR_DELETE,
    verified=VERIFIED_FALSE,
    important_numbers=IMPORTANT_NUMBERS_FOR_DELETE,
    addition_info=ADDITION_INFO_FOR_DELETE,
    addition_number=ADDITION_NUMBER_FOR_DELETE
)

UPDATE_ENTITY_TEST_DATA = create_entity_update_data(
    title=ENTITY_TITLE_FOR_UPDATE,
    verified=VERIFIED_FALSE,
    important_numbers=IMPORTANT_NUMBERS_FOR_UPDATE,
    addition_info=ADDITION_INFO_FOR_UPDATE,
    addition_number=ADDITION_NUMBER_FOR_UPDATE
)
