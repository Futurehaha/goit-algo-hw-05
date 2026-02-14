def parse_input(user_input):
    """
    Розбирає введений рядок користувача на команду та аргументи.
    Повертає команду у нижньому регістрі та список аргументів.
    """
    parts = user_input.split()
    if not parts:
        return "", []
    cmd, *args = parts
    return cmd.strip().lower(), args


def input_error(func):
    """Декоратор для обробки помилок."""
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except KeyError as exce:
            return f"Contact '{exce.args[0]}' not found."
        except IndexError:
            return "Enter user name."
    return inner


@input_error
def add_contact(args, contacts):
    """Додає новий контакт або перезаписує існуючий."""
    if len(args) != 2:
        return "Give me name and phone please."
    name, phone = args
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args, contacts):
    """Змінює номер телефону існуючого контакту."""
    if len(args) != 2:
        return "Give me name and new phone please."
    name, new_phone = args
    if name not in contacts:
        return f"Contact '{name}' not found."
    contacts[name] = new_phone
    return "Contact updated."


@input_error
def show_phone(args, contacts):
    """Показує номер телефону для вказаного контакту."""
    if len(args) != 1:
        return "Enter user name."
    name = args[0]
    if name not in contacts:
        return f"Contact '{name}' not found."
    return f"{name}: {contacts[name]}"


@input_error
def show_all(contacts):
    """Виводить усі контакти з номерами телефонів."""
    if not contacts:
        return "No contacts found."
    result = "All contacts:\n"
    for name, phone in contacts.items():
        result += f"{name}: {phone}\n"
    return result.strip()


def main():
    contacts = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ").strip()
        if not user_input:
            continue

        command, args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()