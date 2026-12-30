def even_or_odd(text):
    """Визначає, чи парне число записане в тексті."""
    try:
        number = int(text)
    except ValueError:
        return f"'{text}' - це не ціле число"

    if number % 2 == 0:
        return f"Число {number} парне"
    else:
        return f"Число {number} непарне"


if __name__ == "__main__":
    print(even_or_odd(input("Введіть ціле число: ")))
