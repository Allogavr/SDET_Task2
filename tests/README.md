# API Automation Testing Project

## Описание
Проект представляет собой набор API тестов для приложения управления сущностями. 
Тесты охватывают все основные операции:
- **Create** — создание новой сущности
- **Read** — получение сущности по ID и получение списка всех сущностей
- **Update** — обновление существующей сущности
- **Delete** — удаление сущности

## Установка
### 1. Клонируйте репозиторий
git clone <repository-url>

### 2. Создайте виртуальное окружение
python -m venv venv

### 3. Активируйте виртуальное окружение
**Windows:**
venv\Scripts\activate
**Linux/macOS:**
source venv/bin/activate

### 4. Установите зависимости
pip install -r requirements.txt

##  Конфигурация
### config.py
Содержит базовый URL API сервера. По умолчанию:
import os
BASE_URL = os.getenv("BASE_URL", "http://localhost:8080")

##  Запуск тестов
### Запуск всех тестов
pytest
### Запуск с параллельным выполнением (4 процесса)
pytest -n 4
### Запуск с автоматическим определением количества процессов
pytest -n auto
### Запуск конкретного теста
pytest test_api.py::test_create_entity
### Запуск тестов с определённым маркером
pytest -m smoke
pytest -m regression
### Запуск с подробным выводом
pytest -v

##  Allure отчёты
### Генерация Allure отчёта
pytest --alluredir=allure-results
### Просмотр отчёта
allure serve allure-results

## Покрытие тестами
Все тесты используют **Pydantic модели** для десериализации данных из JSON ответов сервера:
