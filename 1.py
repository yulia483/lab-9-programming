"""Найти самое часто встречающееся слово в тексте."""

text = "Код работает быстро. Код понятный и простой."
# Очистка от знаков препинания, приведение к нижнему регистру и разбиение на слова
words = text.lower().replace(".", "").split()
# Через словарь (Dict Comprehension): set(words) убирает дубликаты, чтобы не считать одно слово дважды
word_freq = {word: words.count(word) for word in set(words)}
# Поиск максимума: передаём метод get в key, чтобы сравнивать слова по их количеству (значениям)
most_common = max(word_freq, key=word_freq.get)
print(f"Словарь частот: {word_freq}")
print(f"Самое частое: {most_common} ({word_freq[most_common]} раз)")
