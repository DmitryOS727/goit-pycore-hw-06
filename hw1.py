from collections import UserDict

# Базовий клас
class Field:
    def __init__(self, value):
        self.value = value

    # Перетворення об'єкта у рядок
    def __str__(self):
        return str(self.value)


# Клас для зберігання імені контакту
class Name(Field):
    def __init__(self, value):
        # Перевірка що ім'я не пусте
        if not value or not str(value).strip():
            raise ValueError("Ім'я не може бути порожнім")
        super().__init__(str(value).strip())


# Клас для зберігання телефону
class Phone(Field):
    def __init__(self, value):
        value = str(value).strip()

        # Валідація - 10 цифр
        if not (value.isdigit() and len(value) == 10):
            raise ValueError("Телефон має містити рівно 10 цифр")

        super().__init__(value)


# Клас контакту (запису)
class Record:
    def __init__(self, name):
        # Робимо ім'я як об'єкт Name
        self.name = Name(name)

        # Список телефонів
        self.phones = []

    # Додати телефон
    def add_phone(self, phone):
        self.phones.append(Phone(phone))

    # Видалити телефон
    def remove_phone(self, phone):
        phone = str(phone).strip()
        for i, p in enumerate(self.phones):
            if p.value == phone:
                self.phones.pop(i)
                return
        raise ValueError("Телефон не знайдено")

    # Редагувати телефон 
    def edit_phone(self, old_phone, new_phone):
        old_phone = str(old_phone).strip()
        new_phone_obj = Phone(new_phone)

        for i, p in enumerate(self.phones):
            if p.value == old_phone:
                self.phones[i] = new_phone_obj
                return

        raise ValueError("Старий телефон не знайдено")
    
    # Знайти телефон 
    def find_phone(self, phone):
        phone = str(phone).strip()
        for p in self.phones:
            if p.value == phone:
                return p
        return None

    def __str__(self):
        phones_str = "; ".join(p.value for p in self.phones)
        return f"Contact name: {self.name.value}, phones: {phones_str}"


# Клас адресної книги
class AddressBook(UserDict):

    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        name = str(name).strip()
        return self.data.get(name)

    def delete(self, name):
        name = str(name).strip()
        self.data.pop(name, None)

# Перевірка роботи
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
