import string

def find_common_words(text1: str, text2: str) -> set[str]:
    """Находит общие слова в двух текстах с помощью множеств."""
    # Убираем знаки препинания и разбиваем на уникальные слова в нижнем регистре
    translator = str.maketrans("", "", string.punctuation)
    words1: set[str] = set(text1.lower().translate(translator).split())
    words2: set[str] = set(text2.lower().translate(translator).split())

    # Оператор & выполняет пересечение множеств
    return words1 & words2

t1 = "Python это мощный и простой язык."
t2 = "Язык Python отлично подходит для анализа данных."
print("Общие слова:", find_common_words(t1, t2))
