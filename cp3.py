from typing import Iterable, Iterator, TypeVar

T = TypeVar("T")

def batch_generator(iterable: Iterable[T], size: int) -> Iterator[list[T]]:
    """Лениво разбивает последовательность на подсписки заданного размера."""
    batch: list[T] = []
    for item in iterable:
        batch.append(item)
        # Как только набрали size элементов, отдаём пакет и сбрасываем буфер
        if len(batch) == size:
            yield batch
            batch = []
    # Отдаём оставшиеся элементы, если их меньше size
    if batch:
        yield batch

data = [1, 2, 3, 4, 5, 6, 7]
for chunk in batch_generator(data, 3):
    print(chunk)
