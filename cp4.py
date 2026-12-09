from typing import TypeVar

K = TypeVar("K")
V = TypeVar("V")

def invert_dict(original: dict[K, V]) -> dict[V, list[K]]:
    """Меняет ключи и значения местами через dict comprehension с учётом дубликатов."""
    # Для каждого уникального значения из original собираем список всех ключей, которым оно принадлежало
    return {
        val: [k for k, v in original.items() if v == val]
        for val in set(original.values())
    }
students = {"Иван": 5, "Мария": 4, "Пётр": 5, "Анна": 3}
print("Инвертированный словарь:", invert_dict(students))
