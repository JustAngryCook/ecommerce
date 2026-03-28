"""
Общие фикстуры для тестов.
"""

import pytest
from src.classes import Product, Category


@pytest.fixture
def products_list() -> list:
    """Список тестовых товаров."""
    return [
        Product("Ноутбук", "Игровой ноутбук", 100000.0, 10),
        Product("Телефон", "Смартфон", 50000.0, 20),
        Product("Планшет", "Для работы", 30000.0, 15),
    ]


@pytest.fixture
def categories_list(products_list) -> list:
    """Список тестовых категорий."""
    return [
        Category("Электроника", "Гаджеты", [products_list[0], products_list[1]]),
        Category("Компьютеры", "Ноутбуки и ПК", [products_list[0]]),
        Category("Аксессуары", "Для устройств", []),
    ]
