from collections import UserDict


class Field:
    """Базовий клас для полів запису контакту."""

    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    """Зберігати ім'я контакту. Обов'язкове поле."""


class Phone(Field):
    """
    Зберігати номер телефону контакту з валідацією формату.

    Args:
        value (str): Рядок із номером телефону (рівно 10 цифр).

    Raises:
        ValueError: Якщо номер не складається рівно з 10 цифр.
    """

    def __init__(self, value):
        # Перевірити, що значення складається рівно з 10 цифр
        if not value.isdigit() or len(value) != 10:
            raise ValueError(f"Неправильний формат телефону: {value}. Має бути рівно 10 цифр.")
        super().__init__(value)


class Record:
    """
    Зберігати інформацію про контакт: ім'я та список телефонів.

    Args:
        name (str): Ім'я контакту.
    """

    def __init__(self, name):
        # Зберегти ім'я як об'єкт Name
        self.name = Name(name)
        # Ініціалізувати порожній список телефонів
        self.phones = []

    def add_phone(self, phone: str) -> None:
        """
        Додати телефон до запису.

        Args:
            phone (str): Рядок із номером телефону (10 цифр).
        """
        # Створити об'єкт Phone (з вбудованою валідацією) і додати до списку
        self.phones.append(Phone(phone))

    def remove_phone(self, phone: str) -> None:
        """
        Видалити телефон із запису.

        Args:
            phone (str): Номер телефону для видалення.
        """
        # Знайти телефон у списку за значенням і видалити його
        for p in self.phones:
            if p.value == phone:
                self.phones.remove(p)
                return

    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        """
        Замінити існуючий телефон на новий.

        Args:
            old_phone (str): Поточний номер телефону.
            new_phone (str): Новий номер телефону (10 цифр).

        Raises:
            ValueError: Якщо старий номер не знайдено в записі.
        """
        # Пройтись по списку телефонів і знайти потрібний
        for i, p in enumerate(self.phones):
            if p.value == old_phone:
                # Замінити знайдений телефон новим об'єктом Phone
                self.phones[i] = Phone(new_phone)
                return
        # Якщо телефон не знайдено — повідомити про помилку
        raise ValueError(f"Телефон {old_phone} не знайдено в записі.")

    def find_phone(self, phone: str):
        """
        Знайти телефон у записі за значенням.

        Args:
            phone (str): Номер телефону для пошуку.

        Returns:
            Phone | None: Об'єкт Phone якщо знайдено, інакше None.
        """
        # Перебрати список і повернути перший збіг
        for p in self.phones:
            if p.value == phone:
                return p
        return None

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"


class AddressBook(UserDict):
    """Зберігати записи контактів та керувати ними."""

    def add_record(self, record: Record) -> None:
        """
        Додати запис до адресної книги.

        Args:
            record (Record): Об'єкт запису для додавання.
        """
        # Використати ім'я як ключ у словнику
        self.data[record.name.value] = record

    def find(self, name: str):
        """
        Знайти запис за іменем.

        Args:
            name (str): Ім'я контакту для пошуку.

        Returns:
            Record | None: Об'єкт Record якщо знайдено, інакше None.
        """
        # Повернути запис або None якщо не знайдено
        return self.data.get(name)

    def delete(self, name: str) -> None:
        """
        Видалити запис за іменем.

        Args:
            name (str): Ім'я контакту для видалення.
        """
        # Видалити запис із словника, якщо він існує
        self.data.pop(name, None)


if __name__ == "__main__":
    # Створення нової адресної книги
    book = AddressBook()

    # Створення запису для John
    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")

    # Додавання запису John до адресної книги
    book.add_record(john_record)

    # Створення та додавання нового запису для Jane
    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    # Виведення всіх записів у книзі
    for name, record in book.data.items():
        print(record)

    # Знаходження та редагування телефону для John
    john = book.find("John")
    john.edit_phone("1234567890", "1112223333")

    print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

    # Пошук конкретного телефону в записі John
    found_phone = john.find_phone("5555555555")
    print(f"{john.name}: {found_phone}")  # Виведення: 5555555555

    # Видалення запису Jane
    book.delete("Jane")
