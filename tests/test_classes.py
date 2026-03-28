"""
Тесты для классов Product и Category.
"""

import pytest
from src.classes import Product, Category


@pytest.fixture
def sample_product() -> Product:
    """Фикстура для создания тестового товара."""
    return Product("Ноутбук", "Мощный игровой ноутбук", 99999.99, 5)


@pytest.fixture
def sample_category(sample_product) -> Category:
    """Фикстура для создания тестовой категории."""
    return Category("Электроника", "Различные электронные устройства", [sample_product])


class TestProduct:
    """Тесты для класса Product."""

    def test_product_initialization(self, sample_product):
        """Тест корректной инициализации объекта Product."""
        assert sample_product.name == "Ноутбук"
        assert sample_product.description == "Мощный игровой ноутбук"
        assert sample_product.price == 99999.99
        assert sample_product.quantity == 5

    def test_product_with_different_types(self):
        """Тест создания продукта с разными типами данных."""
        product = Product("Телефон", "Смартфон", 49999.50, 10)
        assert isinstance(product.name, str)
        assert isinstance(product.description, str)
        assert isinstance(product.price, float)
        assert isinstance(product.quantity, int)

    def test_product_with_zero_quantity(self):
        """Тест создания продукта с нулевым количеством."""
        product = Product("Книга", "Интересная книга", 999.99, 0)
        assert product.quantity == 0


class TestCategory:
    """Тесты для класса Category."""

    def test_category_initialization(self, sample_category):
        """Тест корректной инициализации объекта Category."""
        assert sample_category.name == "Электроника"
        assert sample_category.description == "Различные электронные устройства"
        assert len(sample_category.products) == 1
        assert isinstance(sample_category.products[0], Product)

    def test_category_empty_products(self):
        """Тест создания категории без товаров."""
        category = Category("Книги", "Различные книги")
        assert category.name == "Книги"
        assert category.description == "Различные книги"
        assert category.products == []

    def test_category_count_increment(self):
        """Тест автоматического подсчета количества категорий."""
        initial_count = Category.category_count

        Category("Тест1", "Описание1")
        Category("Тест2", "Описание2")

        assert Category.category_count == initial_count + 2

    def test_product_count_increment(self):
        """Тест автоматического подсчета количества продуктов."""
        initial_count = Category.product_count

        product1 = Product("Товар1", "Описание1", 100.0, 5)
        product2 = Product("Товар2", "Описание2", 200.0, 3)

        Category("Категория1", "Описание1", [product1])
        Category("Категория2", "Описание2", [product1, product2])

        expected_count = initial_count + 1 + 2
        assert Category.product_count == expected_count

    def test_category_products_type(self):
        """Тест, что в списке продуктов хранятся объекты Product."""
        product = Product("Товар", "Описание", 100.0, 5)
        category = Category("Категория", "Описание", [product])

        assert isinstance(category.products[0], Product)

    def test_multiple_categories_count(self):
        """Тест подсчета нескольких категорий."""
        Category.category_count = 0  # Сброс для чистоты теста

        Category("Кат1", "Описание1")
        Category("Кат2", "Описание2")
        Category("Кат3", "Описание3")

        assert Category.category_count == 3
