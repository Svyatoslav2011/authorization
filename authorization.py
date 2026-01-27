from main import load_key
from cryptography.fernet import Fernet


def get_fernet():
    key = load_key()
    return Fernet(key)


def authorization(login, password, fernet):
    with open("passwords.txt", "r") as file:
        for line in file:
            data = line.strip()
            stored_login, encrypted_password = data.split("|")
            if stored_login == login:
                decrypted_password = fernet.decrypt(encrypted_password.encode()).decode()
                if password == decrypted_password:
                    return True
                else:
                    return False


def main():
    fernet = get_fernet()
    while True:
        login = input("Введите логин: ")
        password = input("Введите пароль: ")

        if authorization(login, password, fernet):
            print("Добро пожаловать!")
            break
        else:
            print("Неверный логин или пароль!")


if __name__ == "__main__":
    main()
