from main import load_key
from cryptography.fernet import Fernet


def authorization(f):
    login = input("Введите логин: ")
    password = input("Введите пароль: ")
    with open("passwords.txt", "r") as file:
        lines = file.readlines()
    for line in lines:
        line = line.strip()
        stored_login, encrypted_password = line.split("|")
        if login == stored_login:
            decrypted_password = f.decrypt(encrypted_password.encode()).decode()
            if password == decrypted_password:
                return True
            else:
                return False
    return False

def main():
    key = load_key()
    f = Fernet(key)
    while True:
         if authorization(f):
             print("Доступ разрешён!")
             break
         else:
             print("Ошибка! Попробуйте ещё раз")

if __name__ == "__main__":
    main()