# Звіт до роботи

## Тема: Знайомство з ООП
### Мета роботи: навчитись використовувати основні принципи ООП: розглянути конструкції побудови класу (атрибути, властивості, методи екземпляра, класу та статичні), створювати об'єкти та працювати з ними
**Студент:** Миколів Катерина, група КН-32, **Дата:** 30.12.2026

---
### Файли роботи
| Файл | Що містить |
| --- | --- |
| [my_name.py](./my_name.py) | програма з інструкції, у список додано моє ім'я |
| [first_class.ipynb](./first_class.ipynb) | усі завдання та приклади з лекцій з результатами |

---
### Виконання роботи
Частину прикладів сховано у згорнутих блоках: щоб побачити код і результат, натисніть на рядок зі стрілкою.

## 1. Словник проти об'єкта
<details>
<summary>Оцінки студентів у словнику</summary>

```python
students_marks = {
    "Любомир": {"ООП": 90, "Бази даних": 80},
    "Василь": {"ООП": 30, "Бази даних": 40},
}
print(students_marks["Любомир"]["ООП"])
students_marks["Василь"]["Математика"] = 550  # помилку в даних ніхто не помітить
print(students_marks["Василь"])
```
Результат:
```text
90
{'ООП': 30, 'Бази даних': 40, 'Математика': 550}
```

</details>

Програма прийняла оцінку 550, хоча такої не буває. Тепер те саме з класом, до якого додано метод `best_subject()`:
```python
class Student:
    def __init__(self, name: str, marks: dict[str, int]) -> None:
        self.name = name
        self._marks = marks

    @property
    def average(self) -> float:
        return sum(self._marks.values()) / len(self._marks)

    def set_mark(self, subject: str, mark: int) -> None:
        if not 0 <= mark <= 100:
            raise ValueError("Оцінка має бути від 0 до 100")
        self._marks[subject] = mark

    # Доповнення: предмет з найвищою оцінкою
    def best_subject(self):
        return max(self._marks, key=self._marks.get)


lubomyr = Student("Любомир", {"ООП": 90, "Бази даних": 80})
lubomyr.set_mark("Математика", 70)
print("Середній бал:", lubomyr.average)
print("Найкращий предмет:", lubomyr.best_subject())

try:
    lubomyr.set_mark("ООП", 150)
except ValueError as error:
    print("Помилка:", error)
```
Результат:
```text
Середній бал: 80.0
Найкращий предмет: ООП
Помилка: Оцінка має бути від 0 до 100
```
**Які проблеми словника вирішує клас:**
- **перевірка даних:** метод `set_mark` не дає записати оцінку, більшу за 100, а у словник можна записати будь-що;
- **обчислювані значення:** середній бал рахує властивість `average`, його не треба рахувати вручну щоразу;
- **єдине місце для правил:** дані й дії з ними описано в одному класі, тому правило досить змінити один раз.

**Динамічний атрибут:**
```python
# Динамічний атрибут: додаємо його лише одному об'єкту
lubomyr.group = "КН-31"
vasyl = Student("Василь", {"ООП": 30, "Бази даних": 40})

print("Любомир має group?", hasattr(lubomyr, "group"))
print("Василь має group?", hasattr(vasyl, "group"))
```
Результат:
```text
Любомир має group? True
Василь має group? False
```
Атрибути з `__init__` має кожен об'єкт класу. Динамічний атрибут `group` з'явився лише в об'єкта `lubomyr`, а у `vasyl` його немає.

---
## 2. Перша програма на ООП
<details>
<summary>Код програми з інструкції та результат</summary>

```python
class MyName:
    """Опис класу / Документація
    """
    total_names = 0 #Class Variable

    def __init__(self, name=None) -> None:
        """Ініціалізація класу
        """
        self.name = name if name is not None else self.anonymous_user().name #Class attributes / Instance variables
        MyName.total_names += 1 #modify class variable
        self.my_id = self.total_names

    @property
    def whoami(self) -> str: 
        """Class property
        return: повертаємо імя 
        """
        return f"My name is {self.name}"
    
    @property
    def my_email(self) -> str:
        """Class property
        return: повертаємо емейл
        """
        return self.create_email()
    
    def create_email(self) -> str:
        """Instance method
        """
        return f"{self.name}@itcollege.lviv.ua"

    @classmethod
    def anonymous_user(cls):
        """Classs method
        """
        return cls("Anonymous")
    
    @staticmethod
    def say_hello(message="Hello to everyone!") -> str:
        """Static method
        """
        return f"You say: {message}"


print("Розпочинаємо створювати обєкти!")

names = ("Bohdan", "Marta", None)
all_names = {name: MyName(name) for name in names}

for name, me in all_names.items():
    print(f"""{">*<"*20}
This is object: {me} 
This is object attribute: {me.name} / {me.my_id}
This is {type(MyName.whoami)}: {me.whoami} / {me.my_email}
This is {type(me.create_email)} call: {me.create_email()}
This is static {type(MyName.say_hello)} with defaults: {me.say_hello()} 
This is class variable {type(MyName.total_names)}: from class {MyName.total_names} / from object {me.total_names}
{"<*>"*20}""")

print(f"We are done. We create {me.total_names} names! ??? Why {MyName.total_names}?")
```
Результат:
```text
Розпочинаємо створювати обєкти!
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x0000026ED6A374D0> 
This is object attribute: Bohdan / 1
This is <class 'property'>: My name is Bohdan / Bohdan@itcollege.lviv.ua
This is <class 'method'> call: Bohdan@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone! 
This is class variable <class 'int'>: from class 4 / from object 4
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x0000026ED6887D90> 
This is object attribute: Marta / 2
This is <class 'property'>: My name is Marta / Marta@itcollege.lviv.ua
This is <class 'method'> call: Marta@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone! 
This is class variable <class 'int'>: from class 4 / from object 4
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x0000026ED68879D0> 
This is object attribute: Anonymous / 4
This is <class 'property'>: My name is Anonymous / Anonymous@itcollege.lviv.ua
This is <class 'method'> call: Anonymous@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone! 
This is class variable <class 'int'>: from class 4 / from object 4
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
We are done. We create 4 names! ??? Why 4?
```

</details>

У файлі [my_name.py](./my_name.py) до списку додано моє ім'я:
```python
names = ("Bohdan", "Marta", None, "Kateryna")
```
Для нового імені програма вивела:
```text
This is object: <__main__.MyName object at 0x000001FC592A29E0> 
This is object attribute: Kateryna / 5
This is <class 'property'>: My name is Kateryna / Kateryna@itcollege.lviv.ua
This is <class 'method'> call: Kateryna@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone! 
This is class variable <class 'int'>: from class 5 / from object 5
We are done. We create 5 names! ??? Why 5?
```

---
## 3. Індивідуальні завдання
Змінений клас `MyName`:
```python
class MyName:
    """Клас зберігає ім'я користувача."""
    total_names = 0  # змінна класу

    def __init__(self, name=None):
        # capitalize() робить першу літеру великою
        self.name = name.capitalize() if name is not None else self.anonymous_user().name
        if not self.name.isalpha():
            raise ValueError("Ім'я може містити лише літери!")
        MyName.total_names += 1
        self.my_id = self.total_names

    @property
    def whoami(self):
        return f"My name is {self.name}"

    @property
    def my_email(self):
        return self.create_email()

    # Нова властивість
    @property
    def full_name(self):
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    # Змінений метод: тепер можна вказати свій домен
    def create_email(self, domain="itcollege.lviv.ua"):
        return f"{self.name}@{domain}"

    # Новий метод: кількість букв імені
    def count_letters(self):
        return len(self.name)

    # Новий метод: дописує рядок у файл
    def save_to_file(self, filename="users.txt"):
        with open(filename, "a", encoding="utf-8") as f:
            f.write(self.full_name + "\n")

    @classmethod
    def anonymous_user(cls):
        return cls("Anonymous")

    @staticmethod
    def say_hello(message="Hello to everyone!"):
        return f"You say: {message}"
```

#### 1. Чому для `None` створюється об'єкт з іменем `Anonymous`?
```python
# Завдання 1. Чому None перетворюється на Anonymous?
user = MyName(None)
print(user.name)
```
Результат:
```text
Anonymous
```
У конструкторі є умова: якщо `name` дорівнює `None`, викликається метод `anonymous_user()`. Він створює об'єкт з іменем `Anonymous`, і це ім'я записується в `self.name`.

#### 2. Як змінити текст привітання?
```python
# Завдання 2. Змінюємо текст привітання: передаємо його як аргумент
print(MyName.say_hello())
print(MyName.say_hello("Вітаю на парі з ООП!"))
```
Результат:
```text
You say: Hello to everyone!
You say: Вітаю на парі з ООП!
```
Метод має параметр `message` зі значенням за замовчуванням. Щоб змінити текст, треба передати свій.

#### 3. Кількість букв імені
```python
# Завдання 3. Кількість букв імені
kateryna = MyName("Kateryna")
print(kateryna.name, "- кількість букв:", kateryna.count_letters())
```
Результат:
```text
Kateryna - кількість букв: 8
```

#### 4. Чому кількість імен різна?
```python
# Завдання 4. Порівнюємо кількість імен у списку і кількість створених об'єктів
MyName.total_names = 0  # починаємо рахувати спочатку
names = ("Bohdan", "Marta", None, "Kateryna")
users = [MyName(name) for name in names]

print("Імен у списку:", len(names))
print("Створено об'єктів:", MyName.total_names)
for user in users:
    print(user.my_id, user.name)
```
Результат:
```text
Імен у списку: 4
Створено об'єктів: 5
1 Bohdan
2 Marta
4 Anonymous
5 Kateryna
```
У списку 4 імені, а об'єктів створено 5. Для `None` метод `anonymous_user()` всередині `__init__` створює ще один об'єкт, і лічильник збільшується двічі. Тому номер 3 пропущено: його отримав допоміжний об'єкт.

#### 5. Ім'я з великої літери
```python
# Завдання 5. Ім'я завжди починається з великої літери
print(MyName("marta").name)
```
Результат:
```text
Marta
```

#### 6. Зміна пошти після `@`
```python
# Завдання 6. Змінюємо частину пошти після @
print(kateryna.create_email())
print(kateryna.create_email("gmail.com"))
```
Результат:
```text
Kateryna@itcollege.lviv.ua
Kateryna@gmail.com
```

#### 7. Перевірка імені
```python
# Завдання 7. Ім'я з цифрами або символами викликає помилку
for name in ["Ivan", "Ivan123", "Iv@n"]:
    try:
        print("Створено:", MyName(name).name)
    except ValueError as error:
        print(name, "- помилка:", error)
```
Результат:
```text
Створено: Ivan
Ivan123 - помилка: Ім'я може містити лише літери!
Iv@n - помилка: Ім'я може містити лише літери!
```

#### 8. Властивість `full_name`
```python
# Завдання 8. Властивість full_name
print(kateryna.full_name)
```
Результат:
```text
User #3: Kateryna (Kateryna@itcollege.lviv.ua)
```

#### 9. Запис у файл
```python
# Завдання 9. Записуємо користувачів у файл
for user in users:
    user.save_to_file()

with open("users.txt", "r", encoding="utf-8") as f:
    print(f.read())
```
Результат:
```text
User #1: Bohdan (Bohdan@itcollege.lviv.ua)
User #2: Marta (Marta@itcollege.lviv.ua)
User #4: Anonymous (Anonymous@itcollege.lviv.ua)
User #5: Kateryna (Kateryna@itcollege.lviv.ua)
```
Режим `"a"` дописує рядки в кінець, тому після кожного запуску записів більшає. Файл `users.txt` додано в `.gitignore`, бо це результат запуску, а не код.

#### 10. Клас `Student(MyName)`
```python
class Student(MyName):
    """Студент - це MyName, у якого є ще й група."""

    def __init__(self, name=None, group="без групи"):
        super().__init__(name)  # викликаємо конструктор MyName
        self.group = group

    @property
    def full_name(self):
        return f"{super().full_name}, група: {self.group}"


student = Student("kateryna", "КН-32")
print(student.full_name)
print("Пошта з класу MyName:", student.my_email)
```
Результат:
```text
User #8: Kateryna (Kateryna@itcollege.lviv.ua), група: КН-32
Пошта з класу MyName: Kateryna@itcollege.lviv.ua
```
`Student` успадкував усе від `MyName`, отримав новий атрибут `group` і свій варіант `full_name`.

---
## 4. Приклади з лекцій
Теми з [матеріалів групи](https://github.com/BobasB/2026_kn32_oop/tree/main/3_lab) виконано на власних прикладах.

<details>
<summary>Порожній клас і динамічні атрибути</summary>

```python
class Book:
    pass  # порожній клас


book = Book()
book.title = "Кобзар"  # атрибут додано вже після створення
print(type(book), book.title)
print(getattr(book, "year", "рік не вказано"))
```
Результат:
```text
<class '__main__.Book'> Кобзар
рік не вказано
```

</details>

<details>
<summary>Конструктор <code>__init__</code></summary>

```python
class Book:
    def __init__(self, title, year=0):
        self.title = title
        self.year = year


for book in [Book("Кобзар", 1840), Book("Лісова пісня")]:
    print(book.title, book.year)
```
Результат:
```text
Кобзар 1840
Лісова пісня 0
```

</details>

<details>
<summary>Властивість і приватні атрибути</summary>

```python
class Account:
    def __init__(self, owner, money):
        self.owner = owner  # публічний атрибут
        self._bank = "Мій банк"  # захищений: змінювати ззовні не варто
        self.__money = money  # приватний: напряму ззовні недоступний

    @property
    def balance(self):
        return f"{self.owner}: {self.__money} грн"


account = Account("Марта", 100)
print(account.balance)
try:
    account.balance = 500
except AttributeError as error:
    print("Властивість змінити не можна:", error)
```
Результат:
```text
Марта: 100 грн
Властивість змінити не можна: property 'balance' of 'Account' object has no setter
```

</details>

<details>
<summary>Методи змінюють стан об'єкта</summary>

```python
class GameCharacter:
    def __init__(self, name, health=100):
        self.name = name
        self.health = health

    def attack(self, other):
        other.health -= 10


player = GameCharacter("Гравець")
mob = GameCharacter("Моб")
player.attack(mob)
player.attack(mob)
print(player.name, player.health)
print(mob.name, mob.health)
```
Результат:
```text
Гравець 100
Моб 80
```

</details>


---
### Відповіді на контрольні питання
1. _Чим відрізняються змінна класу та атрибут екземпляра?_ — Змінна класу одна на всіх: `total_names` спільна для всіх об'єктів. Атрибут екземпляра в кожного об'єкта свій, наприклад `name` або `my_id`.
1. _Коли використовують `@classmethod`, а коли `@staticmethod`?_ — `@classmethod` отримує сам клас (`cls`), тому підходить для створення об'єктів, як `anonymous_user()`. `@staticmethod` не отримує ні об'єкта, ні класу. Його використовують для допоміжних дій, яким не потрібні дані класу, як `say_hello()`.
1. _Для чого потрібен декоратор `@property`?_ — Він дозволяє звертатися до методу як до атрибута, без дужок: `user.full_name`. Значення обчислюється під час звернення, і випадково перезаписати його не можна.
1. _Що таке `self` та коли викликається `__init__`?_ — `self` — це конкретний об'єкт, з яким працює метод. `__init__` викликається автоматично, коли створюємо об'єкт, наприклад `MyName("Marta")`, і задає його початкові атрибути.

---
### Список використаних джерел / використання AI
- [Інструкція до роботи](https://github.com/BobasB/it_college/tree/main/notes/05_OOP_first_class);
- [Матеріали лекцій групи КН-32](https://github.com/BobasB/2026_kn32_oop/tree/main/3_lab);
- [Tutorialspoint: Python Classes and Objects](https://www.tutorialspoint.com/python/python_classes_objects.htm);
- **Використання AI:** роботу виконано за допомогою Claude (Claude Code). AI написав доповнення до класу і приклади, запустив код і підготував текст звіту. Промпт: виконати практичну роботу `05_OOP_first_class` за шаблоном звіту, не складніше, ніж вимагає завдання, і підготувати матеріал для захисту.
- **Що змінено після відповіді AI:** код залишено без змін.

---
### Висновок:
- :question: **Що зроблено в роботі:** порівняно словник і клас, виконано першу програму на ООП, доповнено клас `MyName` новими методами та властивістю, створено клас `Student`, який його успадковує.
- :question: **Чи досягнуто мети роботи:** так, розглянуто атрибути, властивості та всі три види методів, створено об'єкти.
- :question: **Які нові знання отримано:** як створювати класи й об'єкти, чим змінна класу відрізняється від атрибута об'єкта, навіщо потрібні `@property`, `@classmethod` і `@staticmethod`.
- :question: **Чи вдалось відповісти на всі питання задані в ході роботи:** так, відповіді наведено у звіті.
- :question: **Чи вдалося виконати всі завдання:** так, усі завдання виконано.
- :question: **Чи виникли складності у виконанні завдання:** найменш очевидним було те, що об'єктів створюється більше, ніж імен у списку. Відповідь на це є в завданні 4.
- :question: **Чи подобається такий формат здачі роботи (Feedback):** так, зручно мати код, результати й пояснення в одному документі.
- :question: **Побажання для покращення (Suggestions):** побажань немає.
