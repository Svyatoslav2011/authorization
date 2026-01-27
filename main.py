import os
from cryptography.fernet import Fernet


def write_key():
    key = Fernet.generate_key()
    if not os.path.exists('key.key'):
        print("Ключ создан!")
        with open("key.key", "wb") as file:
            file.write(key)
        with open("key.key", "rb") as file:
            text = file.read()
            print(text)
    elif os.path.exists('key.key'):
        print("Ключ уже существует!")


def load_key():
    with open("key.key", "rb") as file:
        return file.read()


def add(fernet):
    login = input("Введите логин: ")
    password = input("Введите пароль: ")
    encrypted_password = fernet.encrypt(password.encode()).decode()
    with open("passwords.txt", "a") as file:
        file.write(f"{login}|{encrypted_password}\n")
    print("Логин и пароль добавлены!")
    


def view(fernet):
    with open("passwords.txt", "r") as file:
        lines = file.readlines()
    if not lines:
        print("Файл passwords.txt пуст!")
        return

    for line in lines:
        line = line.strip()
        login, encrypted_password = line.split("|")
        decrypted_password = fernet.decrypt(encrypted_password.encode()).decode()
        print(f"Логин: {login} | Пароль: {decrypted_password}")


def main():
    write_key()

    if os.path.exists('key.key'):
        print("Ключ не найден!")

    key = load_key()
    fernet = Fernet(key)
    while True:
        print("\n=== Меню ===")
        print("1. Посмотреть логин/пароль")
        print("2. Добавить логин/пароль")
        print("3. Выйти")
        choice = input("Выбери действие от 1-ого до 3-х: ")
        if choice == "1":
            view(fernet)
        elif choice == "2":
            add(fernet)
        elif choice == "3":
            print("Пока!")
            break
        else:
            print("Не понимаю команду! Повторите попытку!!")


if __name__ == "__main__":
    main()
