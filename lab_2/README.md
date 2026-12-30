# Звіт до роботи

## Тема: Основи програмування на Python
### Мета роботи: навчитись застосовувати основні конструкції мови Python, виконати всі приклади та за допомогою AI створити власні приклади, які демонструють особливості конструкцій мови
**Студент:** Миколів Катерина, група КН-32, **Дата:** 30.12.2026

---
### Файли роботи
| Файл | Що містить |
| --- | --- |
| [python_basics.ipynb](./python_basics.ipynb) | усі завдання практичної з результатами |
| [lectures.ipynb](./lectures.ipynb) | матеріали з лекцій групи КН-32 на власних прикладах |
| [guess_game.py](./guess_game.py) | міні-проєкт «Вгадай число» |
| [test_guess_game.py](./test_guess_game.py) | тести для гри |
| [even_or_odd.py](./even_or_odd.py) | програма, яка визначає парність числа |
| [table.md](./table.md) | таблиця студентів, створена програмою |
| [data.json](./data.json), [books.json](./books.json), [results.json](./results.json) | дані у форматі JSON, створені програмами |

---
### Виконання роботи
Приклади з інструкції сховано у згорнутих блоках: щоб побачити код і результат, натисніть на рядок зі стрілкою. Власні приклади видно одразу.

## Частина 1. Основні конструкції

#### 1. Типи даних
Тип кожної змінної виведено через `type()`.

<details>
<summary>Приклад з інструкції та результат</summary>

```python
a = "змінна з текстом"
a1 = 'a'
b = 1  # числова змінна
b1 = 1.1
c = ["a", 1, 1.25, "Слово", a]  # List
d = {"a": "Слово", "b": 1, a: b}  # Dict
e = ("a", a)  # Tuple
f = {"ss", a, b}  # Set

for value in [a, a1, b, b1, c, d, e, f]:
    print(type(value), value)
```
Результат:
```text
<class 'str'> змінна з текстом
<class 'str'> a
<class 'int'> 1
<class 'float'> 1.1
<class 'list'> ['a', 1, 1.25, 'Слово', 'змінна з текстом']
<class 'dict'> {'a': 'Слово', 'b': 1, 'змінна з текстом': 1}
<class 'tuple'> ('a', 'змінна з текстом')
<class 'set'> {1, 'змінна з текстом', 'ss'}
```

</details>

Власний приклад:
```python
# Власний приклад
subjects = ["ООП", "Бази даних", "ООП"]  # list: зберігає порядок і повтори
subjects.append("Мережі")
print("list: ", subjects)

birthday = (15, "травня")  # tuple: змінити не можна
print("tuple:", birthday)
# birthday[0] = 16  # цей рядок викличе TypeError

print("set:  ", set(subjects))  # set: повтори зникають

marks = {"ООП": 5, "Мережі": 4}  # dict: пари «ключ - значення»
marks["Бази даних"] = 5
print("dict: ", marks, "| оцінка з ООП:", marks["ООП"])
```
Результат:
```text
list:  ['ООП', 'Бази даних', 'ООП', 'Мережі']
tuple: (15, 'травня')
set:   {'ООП', 'Бази даних', 'Мережі'}
dict:  {'ООП': 5, 'Мережі': 4, 'Бази даних': 5} | оцінка з ООП: 5
```
**Чим відрізняються `list`, `tuple`, `set`, `dict`:**

| Тип | Запис | Змінюваний | Порядок | Повтори |
| --- | --- | --- | --- | --- |
| `list` | `[1, 2]` | так | зберігає, є індекси | дозволені |
| `tuple` | `(1, 2)` | ні | зберігає, є індекси | дозволені |
| `set` | `{1, 2}` | так | не гарантує, індексів немає | видаляються |
| `dict` | `{"a": 1}` | так | порядок додавання, доступ за ключем | ключі унікальні |

Елементи `set` і ключі `dict` мають бути hashable (наприклад, `str`, `int`), тому список туди додати не можна.

#### 2. Вбудовані константи та зарезервовані слова
```python
print("Перша константа: ", True)
print(f"Як можна так робити вивід? {True}")

# Власний приклад
print("False:", False, type(False))
print("None:", None, type(None))
print("Порожній список як bool:", bool([]), "| непорожній:", bool([1, 2]))
```
Результат:
```text
Перша константа:  True
Як можна так робити вивід? True
False: False <class 'bool'>
None: None <class 'NoneType'>
Порожній список як bool: False | непорожній: True
```
<details>
<summary>Список зарезервованих слів</summary>

```python
help("keywords")
```
Результат:
```text
Here is a list of the Python keywords.  Enter any keyword to get more help.

False               class               global              or
None                continue            if                  pass
True                def                 import              raise
and                 del                 in                  return
as                  elif                is                  try
assert              else                lambda              while
async               except              lazy                with
await               finally             match               yield
break               for                 nonlocal            
case                from                not                 
```

</details>

Зарезервовані слова є частиною синтаксису, тому їх не можна використовувати як назви змінних. Виняток — «м'які» ключові слова, наприклад `match`, `case` і `lazy`: вони мають особливе значення лише в певних конструкціях.

#### 3. Вбудовані функції
```python
print(abs(-12.5), f"є рівним {abs(12.5)}", "і якщо порівняти то: ", abs(-12.5) == abs(12.5))

# Власні приклади
numbers = [7, 2, 9, 4]
print("Найменше:", min(numbers), "Найбільше:", max(numbers), "Сума:", sum(numbers))
print("Відсортований список:", sorted(numbers), "Початковий список:", numbers)
print("Округлення:", round(3.14159, 2), "Довжина слова:", len("Python"))
```
Результат:
```text
12.5 є рівним 12.5 і якщо порівняти то:  True
Найменше: 2 Найбільше: 9 Сума: 22
Відсортований список: [2, 4, 7, 9] Початковий список: [7, 2, 9, 4]
Округлення: 3.14 Довжина слова: 6
```
Функція `sorted` повертає новий список, а початковий не змінює.

#### 4. Цикли
<details>
<summary>Приклад з інструкції та результат</summary>

```python
letters = ["a", "b", "c"]
for i in range(len(letters)):
    print(f"На позиції {i} знаходиться буква {letters[i]}")
else:
    print("Блок else виконується, якщо цикл завершився без `break`")
```
Результат:
```text
На позиції 0 знаходиться буква a
На позиції 1 знаходиться буква b
На позиції 2 знаходиться буква c
Блок else виконується, якщо цикл завершився без `break`
```

</details>

Той самий цикл із `break`:
```python
# Той самий цикл, але з break
for i in range(len(letters)):
    if letters[i] == "b":
        print("Знайшли букву b, зупиняємо цикл")
        break
    print(f"На позиції {i} знаходиться буква {letters[i]}")
else:
    print("Цей рядок не з'явиться, бо був break")
```
Результат:
```text
На позиції 0 знаходиться буква a
Знайшли букву b, зупиняємо цикл
```
Після `break` блок `else` не виконався: він працює лише тоді, коли цикл дійшов до кінця.

Цикл `while`:
```python
# Цикл while: зворотний відлік
count = 3
while count > 0:
    print("До старту:", count)
    count -= 1
print("Старт!")
```
Результат:
```text
До старту: 3
До старту: 2
До старту: 1
Старт!
```

#### 5. Розгалуження
<details>
<summary>Приклад з інструкції та результат</summary>

```python
from random import randint
A = randint(0, 1)
print(f"Значить А={A}" if A else "Але може бути що А={}".format(A))
```
Результат:
```text
Значить А=1
```

</details>

Число випадкове, тому результат може змінюватись. Умова `if A` працює, бо `0` вважається `False`, а `1` — `True`.

Власний приклад (замість довгого `if` / `elif` можна взяти словник, як на лекції):
```python
# Власний приклад
temperature = 12
if temperature < 0:
    print("Мороз")
elif temperature < 15:
    print("Прохолодно, візьміть куртку")
else:
    print("Тепло")

# Словник замість довгого if / elif
lessons = {"вівторок": "ООП", "четвер": "ООП"}
print(lessons.get("вівторок", "ООП немає"))
print(lessons.get("п'ятниця", "ООП немає"))
```
Результат:
```text
Прохолодно, візьміть куртку
ООП
ООП немає
```

#### 6. Конструкція `try` -> `except` -> `finally`
<details>
<summary>Приклад з інструкції та результат</summary>

```python
A = 0
try:
    print("Що буде якщо", 10/A, "?")
except Exception as e:
    print("Невже це помилка > ", e)
finally:
    print("О це так на тобі!")
```
Результат:
```text
Невже це помилка >  division by zero
О це так на тобі!
```

</details>

Власний приклад:
```python
# Власний приклад: перетворення тексту на число
for text in ["25", "двадцять"]:
    try:
        age = int(text)
        print("Через рік буде", age + 1)
    except ValueError as error:
        print("Помилка:", error)
    finally:
        print(f"Перевірку '{text}' завершено")
```
Результат:
```text
Через рік буде 26
Перевірку '25' завершено
Помилка: invalid literal for int() with base 10: 'двадцять'
Перевірку 'двадцять' завершено
```
Блок `finally` виконався обидва рази: і без помилки, і з помилкою.

#### 7. Контекстний менеджер `with`
<details>
<summary>Приклад з інструкції та результат</summary>

```python
# Приклад з інструкції: виводимо лише перші 5 рядків, бо звіт довгий
try:
    with open("README.md", "r", encoding="utf-8") as f:
        for number, line in enumerate(f):
            if number == 5:
                break
            print(f"{number})> ", line.strip())
except FileNotFoundError:
    print("Файл README.md не знайдено")
```
Результат:
```text
0)>  # Звіт до роботи
1)>  
2)>  ## Тема: Основи програмування на Python
3)>  ### Мета роботи: навчитись застосовувати основні конструкції мови Python, виконати всі приклади та за допомогою AI створити власні приклади, які демонструють особливості конструкцій мови
4)>  **Студент:** Миколів Катерина, група КН-32, **Дата:** 30.12.2026
```

</details>

Власний приклад:
```python
# Власний приклад
with open("shopping.txt", "w", encoding="utf-8") as shopping:
    shopping.write("хліб\nмолоко\n")
    print("Усередині with файл закрито?", shopping.closed)

print("Після with файл закрито?", shopping.closed)

with open("shopping.txt", "r", encoding="utf-8") as shopping:
    print(shopping.read())
```
Результат:
```text
Усередині with файл закрито? False
Після with файл закрито? True
хліб
молоко
```
Після виходу з блоку `with` файл закрився сам, без `close()`. Так буде і тоді, коли всередині сталася помилка.

#### 8. Лямбда-функції
<details>
<summary>Приклад з інструкції та результат</summary>

```python
def a_b_func(a, b):
    return a, b
this_is_lambda = lambda first, age: f'Цей код написав: {first}, Мені {age:10d} років'
print("Це просто функція:", a_b_func, "\nА це лямбда:", this_is_lambda)
print("Це її виклик:", this_is_lambda('Богдан', 1_00_000))
print(this_is_lambda(*a_b_func("a", 1)))
```
Результат:
```text
Це просто функція: <function a_b_func at 0x000001D770F996F0> 
А це лямбда: <function <lambda> at 0x000001D770F997A0>
Це її виклик: Цей код написав: Богдан, Мені     100000 років
Цей код написав: a, Мені          1 років
```

</details>

У цьому прикладі перший рядок показує не результат, а сам об'єкт функції, бо після назви немає дужок `()`. Запис `:10d` виділяє для числа 10 символів, а `*` розпаковує кортеж в окремі аргументи.

Власний приклад:
```python
# Власний приклад: звичайна функція і така сама лямбда
def double(x):
    return x * 2

double_lambda = lambda x: x * 2
print(double(5), double_lambda(5))

# Лямбда каже функції sorted, що сортувати треба за балом
students = [("Іван", 78), ("Марія", 95), ("Олег", 59)]
print(sorted(students, key=lambda student: student[1]))
```
Результат:
```text
10 10
[('Олег', 59), ('Іван', 78), ('Марія', 95)]
```
**Як я розумію лямбда-функції:** це коротка функція без імені, записана одним виразом. Її результат повертається автоматично, без `return`. Вона зручна, коли маленьку функцію треба передати в іншу функцію, наприклад у `sorted`.

#### 9. Основи Python від AI
**Запит:** «Я студентка-початківець і вивчаю Python із використанням Jupyter Notebook. Опиши коротко основи Python: 4-5 головних тем, до кожної 1-2 речення пояснення і один маленький приклад коду (до 8 рядків), який можна запустити в окремій комірці ноутбука. Без input(), без файлів і без сторонніх бібліотек. Відповідай українською.»

**Відповідь AI (Claude Sonnet):** п'ять тем, до кожної коротке пояснення і код. Скорочені пояснення є в ноутбуці, тут наведено код без змін і результати запуску.

<details>
<summary>Змінні та типи даних</summary>

```python
name = "Оля"
age = 18
height = 1.68
is_student = True
print(f"{name}, {age} років, зріст {height} м")
print(type(age), type(name), type(is_student))
```
Результат:
```text
Оля, 18 років, зріст 1.68 м
<class 'int'> <class 'str'> <class 'bool'>
```

</details>

<details>
<summary>Умови</summary>

```python
score = 82
if score >= 90:
    print("Відмінно")
elif score >= 70:
    print("Добре")
else:
    print("Треба ще попрацювати")
```
Результат:
```text
Добре
```

</details>

<details>
<summary>Списки</summary>

```python
fruits = ["яблуко", "банан", "груша"]
fruits.append("слива")
print(fruits[0])    # перший елемент
print(fruits[-1])   # останній елемент
print(len(fruits))  # кількість елементів
```
Результат:
```text
яблуко
слива
4
```

</details>

<details>
<summary>Цикли</summary>

```python
for i in range(1, 4):
    print("Крок", i)

count = 3
while count > 0:
    print("Залишилось:", count)
    count -= 1
```
Результат:
```text
Крок 1
Крок 2
Крок 3
Залишилось: 3
Залишилось: 2
Залишилось: 1
```

</details>

<details>
<summary>Функції</summary>

```python
def rectangle_area(width, height):
    return width * height

print(rectangle_area(3, 4))   # 12
print(rectangle_area(5, 2))   # 10
```
Результат:
```text
12
10
```

</details>

Усі п'ять прикладів від AI запустилися без помилок, результати відповідають очікуваним.

---
## Частина 2. Помилки, файли, JSON та функції

#### 1. Типи помилок
<details>
<summary>Приклад з інструкції та результат</summary>

```python
import random

for i in range(5):
    n = random.randint(0, 2)
    try:
        print(f"{i} / {n} = {i / n}")
    except ZeroDivisionError:
        print(f"Ділити {i} на {n} неможливо")

numbers = [1, 2]
for i in range(4):
    try:
        print(numbers[i])
    except IndexError:
        print(f"У списку лише {len(numbers)} елементи")


def read_int(text: str) -> int:
    try:
        return int(text)
    except ValueError:
        print(f"'{text}' - це не ціле число")
        return 0


print(read_int("12"), read_int("abc"))
```
Результат:
```text
0 / 2 = 0.0
1 / 2 = 0.5
2 / 1 = 2.0
Ділити 3 на 0 неможливо
4 / 1 = 4.0
1
2
У списку лише 2 елементи
У списку лише 2 елементи
'abc' - це не ціле число
12 0
```

</details>

Три різні помилки, кожна зі своїм `except`:
```python
student = {"ім'я": "Іван"}
try:
    print(student["вік"])
except KeyError as error:
    print("KeyError: у словнику немає ключа", error)

try:
    print("1" + 1)
except TypeError as error:
    print("TypeError:", error)

try:
    open("немає.txt", encoding="utf-8")
except FileNotFoundError as error:
    print("FileNotFoundError:", error)
```
Результат:
```text
KeyError: у словнику немає ключа 'вік'
TypeError: can only concatenate str (not "int") to str
FileNotFoundError: [Errno 2] No such file or directory: 'немає.txt'
```
| Помилка | Коли виникає |
| --- | --- |
| `KeyError` | у словнику немає такого ключа |
| `TypeError` | операція не підтримує такі типи (`"1" + 1`) |
| `FileNotFoundError` | файл, який відкриваємо для читання, не існує |
| `ValueError` | тип правильний, але значення не підходить (`int("abc")`) |
| `IndexError` | у списку немає елемента з таким індексом |
| `ZeroDivisionError` | ділення на нуль |

#### 2. Робота з файлами
<details>
<summary>Приклад з інструкції та результат</summary>

```python
with open("table.md", "w", encoding="utf-8") as f:
    f.write("| Ім'я | Бал |\n")
    f.write("|------|-----|\n")

for name, mark in [("Іван", 5), ("Марія", 4)]:
    with open("table.md", "a", encoding="utf-8") as f:
        f.write(f"| {name} | {mark} |\n")

with open("table.md", "r", encoding="utf-8") as f:
    print(f.read())

print(f.closed)  # True: файл закрито автоматично при виході з with
```
Результат:
```text
| Ім'я | Бал |
|------|-----|
| Іван | 5 |
| Марія | 4 |

True
```

</details>

Таблиця з 5 студентів і літерною оцінкою:
```python
def get_letter(mark):
    """Переводить бал (0-100) у літерну оцінку."""
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    if mark >= 50:
        return "E"
    return "F"


group = [(1, "Іван", 95), (2, "Марія", 84), (3, "Олег", 71), (4, "Софія", 63), (5, "Назар", 42)]

with open("table.md", "w", encoding="utf-8") as f:
    f.write("| № | Ім'я | Бал | Оцінка |\n")
    f.write("|---|------|-----|--------|\n")
    for number, name, mark in group:
        f.write(f"| {number} | {name} | {mark} | {get_letter(mark)} |\n")

with open("table.md", "r", encoding="utf-8") as f:
    print(f.read())
```
Результат:
```text
| № | Ім'я | Бал | Оцінка |
|---|------|-----|--------|
| 1 | Іван | 95 | A |
| 2 | Марія | 84 | B |
| 3 | Олег | 71 | C |
| 4 | Софія | 63 | D |
| 5 | Назар | 42 | F |
```
Так ця таблиця виглядає після форматування Markdown:

| № | Ім'я | Бал | Оцінка |
|---|------|-----|--------|
| 1 | Іван | 95 | A |
| 2 | Марія | 84 | B |
| 3 | Олег | 71 | C |
| 4 | Софія | 63 | D |
| 5 | Назар | 42 | F |

#### 3. Формат JSON
<details>
<summary>Приклад з інструкції та результат</summary>

```python
import json

data = {"група": "КН-31", "студенти": [{"ім'я": "Іван", "бал": 5}]}
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)

with open("data.json", encoding="utf-8") as f:
    loaded = json.load(f)
print(loaded["студенти"][0]["ім'я"], loaded == data)
```
Результат:
```text
Іван True
```

</details>

Список із 3 власних словників:
```python
books = [
    {"назва": "Кобзар", "автор": "Тарас Шевченко", "рік": 1840},
    {"назва": "Лісова пісня", "автор": "Леся Українка", "рік": 1911},
    {"назва": "Тигролови", "автор": "Іван Багряний", "рік": 1944},
]
with open("books.json", "w", encoding="utf-8") as f:
    json.dump(books, f, ensure_ascii=False, indent=4)

with open("books.json", "r", encoding="utf-8") as f:
    loaded_books = json.load(f)

for book in loaded_books:
    print(book["назва"])

# Порівняння: з ensure_ascii=False і без нього
print(json.dumps("Кобзар", ensure_ascii=False))
print(json.dumps("Кобзар"))
```
Результат:
```text
Кобзар
Лісова пісня
Тигролови
"Кобзар"
"\u041a\u043e\u0431\u0437\u0430\u0440"
```
**Для чого потрібен `ensure_ascii=False`:** без нього `json` замінює кириличні літери кодами на зразок `\u041a`. Дані при цьому не псуються, але людині такий файл важко читати. З `ensure_ascii=False` кирилиця записується звичайними літерами.

#### 4. Функції, типи та функції як аргументи
<details>
<summary>Приклад з інструкції та результат</summary>

```python
def square_if_positive(x: int) -> int:
    """Повертає квадрат подвоєного числа, якщо воно додатне, інакше 0."""
    return (x * 2) ** 2 if x > 0 else 0


as_lambda = lambda x: (x * 2) ** 2 if x > 0 else 0
print([square_if_positive(x) for x in range(-2, 3)] == [as_lambda(x) for x in range(-2, 3)])


def apply(func, value):
    return func(value)


print(apply(square_if_positive, 3), apply(lambda v: v + 1, 3))
```
Результат:
```text
True
36 4
```

</details>

Функцію передаємо в `apply` без дужок, тобто передаємо сам об'єкт функції, а не результат її виклику.

#### 5. Декоратори
<details>
<summary>Приклад з інструкції та результат</summary>

```python
import time
from functools import wraps


def timer(func):
    @wraps(func)  # зберігає ім'я та docstring оригінальної функції
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__} виконалась за {time.perf_counter() - start:.6f} с")
        return result
    return wrapper


@timer
def slow_sum(n: int) -> int:
    return sum(range(n))


print(slow_sum(100_000))
```
Результат:
```text
slow_sum виконалась за 0.000680 с
4999950000
```

</details>

Декоратор `log_call`, застосований до двох функцій:
```python
def log_call(func):
    """Перед викликом друкує ім'я функції та її аргументи."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Виклик {func.__name__}, аргументи: {args} {kwargs}")
        return func(*args, **kwargs)
    return wrapper


@log_call
def add(x, y):
    return x + y


@log_call
def greet(name):
    return f"Привіт, {name}!"


print(add(2, 3))
print(greet(name="Іван"))
```
Результат:
```text
Виклик add, аргументи: (2, 3) {}
5
Виклик greet, аргументи: () {'name': 'Іван'}
Привіт, Іван!
```
Декоратор `retry(times)`:
```python
def retry(times):
    """Повторює виклик функції до times разів, якщо сталася помилка."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as error:
                    print(f"Спроба {attempt} невдала: {error}")
            print("Усі спроби закінчились")
        return wrapper
    return decorator


@retry(times=5)
def divide_by_random():
    return 10 / random.choice([0, 0, 1])


print("Результат:", divide_by_random())
```
Результат:
```text
Спроба 1 невдала: division by zero
Результат: 10.0
```

#### 6. Міні-проєкт: гра «Вгадай число»
Код гри — у файлі [guess_game.py](./guess_game.py). Запуск: `python guess_game.py`.

Як виконано вимоги:
1. число загадує `random.choice(range(10, 101, 10))`, гравець починає з 50;
1. доступні дії зберігаються у словнику `ACTIONS`;
1. статистика рахується через `statistics.get(action, 0) + 1`;
1. невідома команда не ламає програму: виводиться повідомлення, і гра продовжується;
1. після гри ім'я та кількість кроків зберігаються у файл `results.json`;
1. логіку винесено у функції `move` і `get_hint`, загадане число передається параметром `target`, тому їх легко перевірити тестами.

Приклад гри:
```text
Введіть своє ім'я: Гравець 1
Гравець 1, тобі доступні наступні дії:
w: Збільшити
s: Зменшити
0: Вийти
Твоє число: 50. Загадане число менше
Вибери дію: hello
Невідома дія, спробуй ще раз
Твоє число: 50. Загадане число менше
Вибери дію: s
Твоє число: 40. Загадане число менше
Вибери дію: s
Твоє число: 30. Загадане число менше
Вибери дію: s
Твоє число: 20. Загадане число менше
Вибери дію: s
Гра завершена. Було загадано число 10
Статистика дій:
Зменшити: 4 разів
```
Вміст `results.json` після гри:
```json
{
    "ім'я": "Гравець 1",
    "кроків": 4
}
```
Результат тестів, команда `python -m unittest -v`:
```text
test_hint (test_guess_game.TestGuessGame.test_hint) ... ok
test_move_down (test_guess_game.TestGuessGame.test_move_down) ... ok
test_move_up (test_guess_game.TestGuessGame.test_move_up) ... ok
test_unknown_action (test_guess_game.TestGuessGame.test_unknown_action) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
```

---
## Додаткові завдання
#### 1. Парне чи непарне число
Програма — у файлі [even_or_odd.py](./even_or_odd.py), число вона запитує через `input`. Перевірка її функції:
```python
from even_or_odd import even_or_odd

for text in ["8", "7", "abc"]:
    print(even_or_odd(text))
```
Результат:
```text
Число 8 парне
Число 7 непарне
'abc' - це не ціле число
```

#### 2. Числа, більші за середнє
```python
random_numbers = [random.randint(1, 100) for _ in range(10)]
average = sum(random_numbers) / len(random_numbers)
print("Числа:", random_numbers)
print("Середнє:", average)
print("Більші за середнє:", [number for number in random_numbers if number > average])
```
Результат:
```text
Числа: [48, 67, 83, 51, 84, 87, 40, 69, 35, 50]
Середнє: 61.4
Більші за середнє: [67, 83, 84, 87, 69]
```

#### 3. Функція `count_words(text)`
```python
def count_words(text):
    """Повертає словник «слово -> кількість входжень»."""
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


print(count_words("кіт бачить кота а кіт спить"))
print(count_words("Python простий тому я вивчаю python"))
```
Результат:
```text
{'кіт': 2, 'бачить': 1, 'кота': 1, 'а': 1, 'спить': 1}
{'python': 2, 'простий': 1, 'тому': 1, 'я': 1, 'вивчаю': 1}
```
Слова переводяться у нижній регістр, тому `Python` і `python` рахуються як одне слово. Слова «кіт» і «кота» програма вважає різними.

---
## Матеріали з лекцій
Теми з [репозиторію групи](https://github.com/BobasB/2026_kn32_oop/tree/main/2_lab) виконано на власних прикладах у файлі [lectures.ipynb](./lectures.ipynb).

Завдання про M&M's: порахувати цукерки за кольорами циклами `while` і `for`.
```python
import random

colors = ["Червоний", "Жовтий", "Зелений", "Синій", "Коричневий"]
pack = random.randint(20, 30)
print("У пачці цукерок:", pack)

# Варіант 1: цикл while рахує лише червоні
left = pack
red = 0
while left > 0:
    if random.choice(colors) == "Червоний":
        red += 1
    left -= 1
print("while: червоних", red)

# Варіант 2: цикл for рахує всі кольори у словнику
counts = {}
for _ in range(pack):
    color = random.choice(colors)
    counts[color] = counts.get(color, 0) + 1

for color, count in counts.items():
    print(f"for: {color} - {count} ({count / pack * 100:.1f}%)")
```
Результат:
```text
У пачці цукерок: 26
while: червоних 3
for: Зелений - 6 (23.1%)
for: Червоний - 6 (23.1%)
for: Коричневий - 6 (23.1%)
for: Синій - 6 (23.1%)
for: Жовтий - 2 (7.7%)
```

<details>
<summary>Casting, індекси та слайсинг</summary>

```python
number_text = "15"
number = int(number_text)  # явне перетворення (casting)
print(number_text + "5", number + 5)  # конкатенація і додавання

word = "Програмування"
print(word[0], word[-1])  # перша й остання літера
print(word[0:8])  # індекси від 0 до 7
print(word[::2])  # кожна друга літера
print(word[::-1])  # реверс стрічки (задача зі співбесіди)
```
Результат:
```text
155 20
П я
Програму
Пормвня
яннавумаргорП
```

</details>

<details>
<summary>Дублікати та читання JSON</summary>

```python
import json

numbers = [10, 20, 10, 3, 4, 3]
print("Без дублікатів:", set(numbers))

with open("data.json", "r", encoding="utf-8") as f:
    data = json.load(f)
print("Група з JSON-файлу:", data["група"])
```
Результат:
```text
Без дублікатів: {10, 3, 20, 4}
Група з JSON-файлу: КН-31
```

</details>

<details>
<summary>Форматування стрічок</summary>

```python
print("Вивчаємо {0} і {1}, бо {0} - це цікаво".format("Python", "Git"))

name = "Іван"
email = f"""
Привіт, {name}!
Запрошуємо на лекцію з ООП.
{'-' * 20}
"""
print(email)
print(list(map(len, ["ООП", "Python"])))  # map застосовує len до кожного елемента
```
Результат:
```text
Вивчаємо Python і Git, бо Python - це цікаво

Привіт, Іван!
Запрошуємо на лекцію з ООП.
--------------------

[3, 6]
```

</details>

<details>
<summary><code>break</code> і <code>continue</code></summary>

```python
for i in range(10):
    if i == 2:
        continue  # пропускаємо число 2
    if i == 5:
        break  # зупиняємо цикл на числі 5
    print("Число", i)
```
Результат:
```text
Число 0
Число 1
Число 3
Число 4
```

</details>

<details>
<summary>Скорочений <code>if</code> і list comprehension</summary>

```python
def check_number(x):
    if x > 0:
        return "додатне"
    return "від'ємне або нуль"

print(check_number(5), "|", check_number(-5))
print([x ** 2 for x in range(5)])  # новий список одним рядком
print([x for x in range(10) if x % 2 == 0])  # лише парні числа
```
Результат:
```text
додатне | від'ємне або нуль
[0, 1, 4, 9, 16]
[0, 2, 4, 6, 8]
```

</details>

<details>
<summary>Ділення на випадкове число</summary>

```python
for _ in range(5):
    number = random.choice([-2, -1, 0, 1, 2])
    try:
        print(f"1 / {number} =", 1 / number)
    except ZeroDivisionError:
        print("Ділення на нуль неможливе")
```
Результат:
```text
Ділення на нуль неможливе
1 / -1 = -1.0
Ділення на нуль неможливе
1 / 1 = 1.0
1 / -1 = -1.0
```

</details>

<details>
<summary>Функція як аргумент</summary>

```python
def say_hello():
    return "Привіт!"

def call_function(function):
    return function()

saved = say_hello  # без дужок: зберігаємо саму функцію
print(saved())
print(call_function(say_hello))
```
Результат:
```text
Привіт!
Привіт!
```

</details>


---
### Відповіді на контрольні питання
1. _Чим відрізняються `list`, `tuple`, `set`, `dict`? Які з них змінювані?_ — `list` зберігає елементи по порядку і дозволяє повтори, `tuple` такий самий, але його не можна змінити. `set` зберігає лише унікальні елементи без індексів, `dict` зберігає пари «ключ — значення». Змінювані: `list`, `set`, `dict`.
1. _Коли виконується блок `else` у циклі `for`?_ — Коли цикл пройшов усі елементи й не був перерваний через `break`. Це зручно для пошуку: в `else` можна написати, що нічого не знайдено.
1. _Для чого потрібен `finally` у `try`?_ — Код у `finally` виконується завжди, незалежно від того, чи була помилка. Його використовують для завершальних дій, наприклад щоб закрити файл або з'єднання.
1. _Чому краще використовувати `with open(...)`?_ — `with` автоматично закриває файл після завершення блоку, навіть якщо всередині сталася помилка. Не треба пам'ятати про `f.close()`.
1. _Чим режими відкриття файлу `"w"` та `"a"` відрізняються?_ — `"w"` стирає старий вміст і записує файл заново, `"a"` дописує нові дані в кінець. Обидва режими створюють файл, якщо його ще немає.
1. _Що таке `lambda`-функція і чим вона відрізняється від звичайної?_ — Це коротка функція без імені, яка складається з одного виразу й автоматично повертає його результат. Звичайна функція створюється через `def`, має ім'я і може містити багато рядків.
1. _Що таке декоратор і для чого потрібен `functools.wraps`?_ — Декоратор приймає функцію і повертає нову, яка додає до неї поведінку без зміни її коду. `wraps` зберігає ім'я та опис (docstring) початкової функції, інакше вона називалася б `wrapper`.
1. _Коли краще ловити конкретний виняток, а коли `Exception`?_ — Конкретний виняток ловимо, коли знаємо, яка помилка можлива і що з нею робити. `Exception` підходить для загальних місць, наприклад для `retry` або запису помилки в журнал, бо інакше він може приховати справжню причину.

---
### Список використаних джерел / використання AI
- [Інструкція до роботи](https://github.com/BobasB/it_college/tree/main/notes/04_python_basics);
- [Матеріали лекцій групи КН-32](https://github.com/BobasB/2026_kn32_oop/tree/main/2_lab);
- [Документація Python: типи даних](https://docs.python.org/3.12/library/stdtypes.html);
- [Документація Python: вбудовані функції](https://docs.python.org/3.12/library/functions.html);
- [Документація Python: цикли та розгалуження](https://docs.python.org/3.12/reference/compound_stmts.html);
- **Використання AI:** роботу виконано за допомогою Claude (Claude Code). AI написав власні приклади, гру й тести, запустив код і підготував текст звіту. Промпт: виконати всі завдання практичної роботи `04_python_basics`, оформити звіт за шаблоном і пояснити матеріал для захисту. Окремий запит про основи Python наведено в пункті 9.
- **Що змінено після першої відповіді AI:** я переглянула роботу і запитала, чи не заскладний код для рівня практичної. Після цього гру, тести та власні приклади спрощено до рівня лекцій, додано завдання з лекцій групи, а приклади з інструкції сховано у згорнуті блоки. Ці зміни теж вніс AI.

---
### Висновок:
- :question: **Що зроблено в роботі:** виконано приклади з інструкції та створено власні для типів даних, циклів, розгалужень, обробки помилок, файлів, JSON, лямбда-функцій і декораторів. Створено гру «Вгадай число» з тестами, три додаткові програми, а також опрацьовано матеріали лекцій.
- :question: **Чи досягнуто мети роботи:** так, усі основні конструкції застосовано на практиці.
- :question: **Які нові знання отримано:** як працює `else` у циклі, чим відрізняються типи помилок, як зберігати дані у файлах і JSON, як писати декоратори та перевіряти функції через `unittest`.
- :question: **Чи вдалось відповісти на всі питання задані в ході роботи:** так, відповіді наведено у звіті.
- :question: **Чи вдалося виконати всі завдання:** так, включно із завданнями підвищеної складності.
- :question: **Чи виникли складності у виконанні завдання:** перший варіант гри вийшов заскладним, тому його спростили. Найважча тема — декоратор `retry(times)`, бо він має три вкладені функції.
- :question: **Чи подобається такий формат здачі роботи (Feedback):** так, зручно мати код, результати й пояснення в одному документі.
- :question: **Побажання для покращення (Suggestions):** побажань немає.
