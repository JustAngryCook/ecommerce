"""
Главный модуль для демонстрации работы классов.
"""

from src.classes import Product, Category


def main() -> None:
    """Главная функция для демонстрации работы."""
    print("=" * 50)
    print("E-commerce система")
    print("=" * 50)

    # Создаем продукты
    product1 = Product("iPhone 15", "Смартфон Apple", 99999.99, 10)
    product2 = Product("MacBook Pro", "Ноутбук Apple", 199999.99, 5)
    product3 = Product("AirPods", "Беспроводные наушники", 19999.99, 20)

    # Создаем категории
    electronics = Category("Электроника", "Различные электронные устройства", [product1, product2])
    accessories = Category("Аксессуары", "Аксессуары для устройств", [product3])

    # Выводим информацию
    print(f"\nКатегория: {electronics.name}")
    print(f"Описание: {electronics.description}")
    print(f"Товаров в категории: {len(electronics.products)}")
    for product in electronics.products:
        print(f"  - {product.name}: {product.price:.2f} руб. (в наличии: {product.quantity})")

    print(f"\nКатегория: {accessories.name}")
    print(f"Описание: {accessories.description}")
    print(f"Товаров в категории: {len(accessories.products)}")
    for product in accessories.products:
        print(f"  - {product.name}: {product.price:.2f} руб. (в наличии: {product.quantity})")

    print("\n" + "=" * 50)
    print(f"Всего категорий: {Category.category_count}")
    print(f"Всего товаров: {Category.product_count}")


if __name__ == "__main__":
    main()
