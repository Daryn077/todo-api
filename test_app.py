import pytest
from fastapi.testclient import TestClient

import bll
import dal
from main import app

client = TestClient(app)     # «фальшивый браузер» для отправки запросов


def setup_function():
    # pytest вызывает это ПЕРЕД каждым тестом:
    # очищаем склад, чтобы тесты не мешали друг другу
    dal.tasks.clear()


# ---------- unit-тесты (bll напрямую) ----------

def test_create_task():
    bll.create_task("купить хлеб")
    assert bll.count_tasks() == 1


def test_spaces_are_removed():
    result = bll.create_task("  хлеб  ")
    assert result == "хлеб"


def test_empty_title_raises_error():
    with pytest.raises(bll.EmptyTitleError):   # «ожидаю, что тут будет эта ошибка»
        bll.create_task("   ")


# ---------- API-тесты (через HTTP) ----------

def test_api_add_task():
    r = client.post("/tasks", params={"title": "хлеб"})
    assert r.status_code == 200
    assert r.json() == {"added": "хлеб"}


def test_api_empty_title_returns_400():
    r = client.post("/tasks", params={"title": "   "})
    assert r.status_code == 400
    
def test_api_count():
    # 1. подготовить: добавить две задачи
    client.post("/tasks", params={"title": "хлеб"})
    client.post("/tasks", params={"title": "молоко"})

    # 2. сделать: спросить количество
    r = client.get("/tasks/count")

    # 3. проверить: сравнить ответ с ожидаемым
    assert r.json() == {"count": 2}