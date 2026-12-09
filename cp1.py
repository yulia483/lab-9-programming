def add_item(inventory: dict[str, int], item: str, count: int) -> None:
    """Добавляет товар или прибавляет количество к уже существующему."""
    # get(item, 0) безопасно вернёт 0, если товара ещё нет в словаре
    inventory[item] = inventory.get(item, 0) + count


def update_item(inventory: dict[str, int], item: str, count: int) -> None:
    """Устанавливает новое точное количество товара."""
    if item in inventory:
        inventory[item] = count
    else:
        print(f"Товар '{item}' не найден в инвентаре.")


def remove_item(inventory: dict[str, int], item: str) -> None:
    """Удаляет товар из словаря без ошибки, если его нет."""
    # pop с вторым аргументом None не вызовет KeyError при отсутствии ключа
    if inventory.pop(item, None) is None:
        print(f"Товар '{item}' отсутствует.")


inventory: dict[str, int] = {"яблоки": 10, "хлеб": 5}
add_item(inventory, "молоко", 3)
update_item(inventory, "яблоки", 20)
remove_item(inventory, "хлеб")
print("Инвентарь:", inventory)
