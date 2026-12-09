from typing import Iterator
def prime_generator() -> Iterator[int]:
    """Бесконечный генератор простых чисел."""
    yield 2
    candidate = 3
    # Сохраняем найденные простые числа, чтобы проверять делимость только на них
    primes: list[int] = [2]

    while True:
        # Достаточно проверять делители только до квадратного корня из числа
        limit = int(candidate**0.5)
        is_prime = True
        for p in primes:
            if p > limit:
                break
            if candidate % p == 0:
                is_prime = False
                break

        if is_prime:
            primes.append(candidate)
            yield candidate
        # Чётные числа больше 2 пропускаем сразу
        candidate += 2
        
primes = prime_generator()
first_20 = [next(primes) for _ in range(20)]
print("Первые 20 простых чисел:", first_20)
